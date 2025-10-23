"""Simple standalone GMM experiment for Q3 - guaranteed to work."""

from __future__ import annotations

import time
from pathlib import Path
from typing import Tuple

import matplotlib.pyplot as plt
import numpy as np
import numpy.typing as npt
import pandas as pd

# Load data
data_path = Path(__file__).parent.parent / "data" / "raw" / "old_faithful.csv"
df: pd.DataFrame = pd.read_csv(data_path)
X: npt.NDArray[np.float64] = df.iloc[:, 0].to_numpy(dtype=float)

print(f"Loaded {len(X)} observations")
print(f"Data range: [{X.min():.1f}, {X.max():.1f}]")
print(f"Data mean: {X.mean():.1f}, std: {X.std():.1f}")
# Hyperparameters
K = 2
SIGMA2 = np.array([25.0, 25.0])  # Fixed variances
M0 = 70.0  # Prior mean
TAU02 = 100.0  # Prior variance
N = len(X)

# Sampling configuration
N_ITER = 1500
BURN_IN = 200


def autocorr(x: npt.NDArray[np.float64], max_lag: int = 50) -> npt.NDArray[np.float64]:
    if len(x) == 0:
        return np.array([np.nan])

    centered = x - x.mean()
    c0 = np.dot(centered, centered) / len(centered)
    if c0 <= 0:
        return np.ones(1)

    acf = [1.0]
    for lag in range(1, min(max_lag + 1, len(centered))):
        c_lag = np.dot(centered[:-lag], centered[lag:]) / len(centered)
        acf.append(c_lag / c0)
    return np.array(acf)


def compute_ess(trace: npt.NDArray[np.float64], max_lag: int = 100) -> Tuple[float, npt.NDArray[np.float64], float]:
    finite = np.asarray(trace, dtype=float)
    finite = finite[~np.isnan(finite)]
    if finite.size < 2:
        return np.nan, np.array([np.nan]), np.nan

    acf = autocorr(finite, max_lag=max_lag)
    if acf.size <= 1:
        return float(finite.size), acf, 1.0

    positive_acf = acf[1:][acf[1:] > 0]
    tau = 1 + 2 * positive_acf.sum() if positive_acf.size > 0 else 1.0
    ess = finite.size / tau if tau > 0 else np.nan
    return ess, acf, tau


def first_acf_below(acf: npt.NDArray[np.float64], threshold: float = 0.1) -> float:
    if acf.size == 0 or np.isnan(acf).all():
        return np.nan
    below = np.where(acf < threshold)[0]
    return below[0] if below.size > 0 else float(len(acf))


def settling_iteration(trace: npt.NDArray[np.float64], burn_in: int, tolerance: float = 0.5) -> float:
    """Return the iteration index where running mean stays within tolerance."""
    finite = np.asarray(trace, dtype=float)
    finite = finite[~np.isnan(finite)]
    if finite.size == 0:
        return np.nan

    target = finite.mean()
    running = np.cumsum(finite) / np.arange(1, finite.size + 1)
    within_tol = np.abs(running - target) <= tolerance
    indices = np.where(within_tol)[0]
    for idx in indices:
        if np.all(within_tol[idx:]):
            # Convert post burn-in index to overall iteration count (1-indexed)
            return burn_in + idx + 1
    return np.nan

# Blocked Gibbs sampler
def blocked_gibbs(
    X: npt.NDArray[np.float64],
    K: int,
    sigma2: npt.NDArray[np.float64],
    m0: float,
    tau02: float,
    n_iter: int = 1500,
    burn_in: int = 200,
    seed: int = 42,
) -> Tuple[npt.NDArray[np.int64], npt.NDArray[np.float64]]:
    rng = np.random.default_rng(seed)
    N = len(X)

    # Initialize
    z = rng.integers(0, K, size=N)
    mu = rng.normal(m0, np.sqrt(tau02), size=K)

    # Storage
    z_samples = []
    mu_samples = []

    for iter in range(n_iter):
        # Update z
        for i in range(N):
            log_probs = np.zeros(K)
            for k in range(K):
                log_probs[k] = -0.5 * np.log(2 * np.pi * sigma2[k]) - 0.5 * (X[i] - mu[k])**2 / sigma2[k]
            probs = np.exp(log_probs - log_probs.max())
            probs /= probs.sum()
            z[i] = rng.choice(K, p=probs)

        # Update mu
        for k in range(K):
            mask = (z == k)
            N_k = mask.sum()
            if N_k > 0:
                S_k = X[mask].sum()
                tau_n_inv = 1/tau02 + N_k/sigma2[k]
                tau_n = 1/tau_n_inv
                m_n = tau_n * (m0/tau02 + S_k/sigma2[k])
                mu[k] = rng.normal(m_n, np.sqrt(tau_n))
            else:
                mu[k] = rng.normal(m0, np.sqrt(tau02))

        if iter >= burn_in:
            z_samples.append(z.copy())
            mu_samples.append(mu.copy())

    return np.array(z_samples), np.array(mu_samples)

# Collapsed Gibbs sampler
def collapsed_gibbs(
    X: npt.NDArray[np.float64],
    K: int,
    sigma2: npt.NDArray[np.float64],
    m0: float,
    tau02: float,
    n_iter: int = 1500,
    burn_in: int = 200,
    seed: int = 42,
) -> npt.NDArray[np.int64]:
    rng = np.random.default_rng(seed)
    N = len(X)

    # Initialize
    z = rng.integers(0, K, size=N)

    # Storage
    z_samples = []

    for iter in range(n_iter):
        # Update z (collapsed)
        for i in range(N):
            log_probs = np.zeros(K)
            for k in range(K):
                # Leave-one-out statistics
                mask = (z == k)
                mask[i] = False
                N_k = mask.sum()

                if N_k > 0:
                    S_k = X[mask].sum()
                    tau_n_inv = 1/tau02 + N_k/sigma2[k]
                    tau_n = 1/tau_n_inv
                    m_n = tau_n * (m0/tau02 + S_k/sigma2[k])
                else:
                    tau_n = tau02
                    m_n = m0

                # Predictive variance
                var_pred = sigma2[k] + tau_n
                log_probs[k] = -0.5 * np.log(2 * np.pi * var_pred) - 0.5 * (X[i] - m_n)**2 / var_pred

            probs = np.exp(log_probs - log_probs.max())
            probs /= probs.sum()
            z[i] = rng.choice(K, p=probs)

        if iter >= burn_in:
            z_samples.append(z.copy())

    return np.array(z_samples)

# Run samplers
print("\nRunning blocked Gibbs...")
start = time.perf_counter()
z_blocked, mu_blocked = blocked_gibbs(X, K, SIGMA2, M0, TAU02, n_iter=N_ITER, burn_in=BURN_IN)
blocked_runtime = time.perf_counter() - start

print("Running collapsed Gibbs...")
start = time.perf_counter()
z_collapsed = collapsed_gibbs(X, K, SIGMA2, M0, TAU02, n_iter=N_ITER, burn_in=BURN_IN)
collapsed_runtime = time.perf_counter() - start

# Compute posterior means for collapsed
mu_collapsed = np.zeros((len(z_collapsed), K))
for t in range(len(z_collapsed)):
    for k in range(K):
        mask = (z_collapsed[t] == k)
        if mask.sum() > 0:
            mu_collapsed[t, k] = X[mask].mean()
        else:
            mu_collapsed[t, k] = np.nan

print(f"\nBlocked posterior means: {np.nanmean(mu_blocked, axis=0)}")
print(f"Collapsed posterior means: {np.nanmean(mu_collapsed, axis=0)}")

# Precompute cluster counts per iteration for diagnostics and plotting
blocked_counts_matrix = np.stack([(z_blocked == k).sum(axis=1) for k in range(K)], axis=1)
collapsed_counts_matrix = np.stack([(z_collapsed == k).sum(axis=1) for k in range(K)], axis=1)
blocked_final_counts = blocked_counts_matrix[-1]
collapsed_final_counts = collapsed_counts_matrix[-1]

# Mean and std summaries reused across outputs
blocked_mean_estimates = np.nanmean(mu_blocked, axis=0)
blocked_std_estimates = np.nanstd(mu_blocked, axis=0)
collapsed_mean_estimates = np.nanmean(mu_collapsed, axis=0)
collapsed_std_estimates = np.nanstd(mu_collapsed, axis=0)

# Create output directory
output_dir = Path(__file__).parent.parent / "reports" / "figures"
output_dir.mkdir(parents=True, exist_ok=True)

# MCMC diagnostics (ESS and ACF lags)
print("\n" + "=" * 60)
print("MCMC DIAGNOSTICS")
print("=" * 60)

diagnostic_rows = []
for sampler_name, trace, counts, runtime in [
    ("Blocked", mu_blocked, blocked_counts_matrix, blocked_runtime),
    ("Collapsed", mu_collapsed, collapsed_counts_matrix, collapsed_runtime),
]:
    print(f"\n{sampler_name} Gibbs Sampler:")
    ess_values = []
    lag_values = []
    tau_values = []
    lag1_values = []
    settling_values = []

    for k in range(K):
        component_trace = trace[:, k]
        ess, acf_vals, tau = compute_ess(component_trace)
        lag = first_acf_below(acf_vals, threshold=0.1)
        lag1 = acf_vals[1] if acf_vals.size > 1 else np.nan
        settle_iter = settling_iteration(component_trace, burn_in=BURN_IN)
        ess_values.append(ess)
        lag_values.append(lag)
        tau_values.append(tau)
        lag1_values.append(lag1)
        settling_values.append(settle_iter)

        ess_display = f"{ess:.1f}" if np.isfinite(ess) else "nan"
        lag_display = lag if np.isfinite(lag) else "nan"
        tau_display = f"{tau:.2f}" if np.isfinite(tau) else "nan"
        lag1_display = f"{lag1:.2f}" if np.isfinite(lag1) else "nan"
        settle_display = settle_iter if np.isfinite(settle_iter) else "nan"
        print(
            f"  Component {k}: ESS={ess_display}  lag<0.1={lag_display}  "
            f"tau_int={tau_display}  acf_lag1={lag1_display}  settle_iter={settle_display}"
        )

    iterations_per_second = N_ITER / runtime if runtime > 0 else np.nan
    for k in range(K):
        ess_per_second = ess_values[k] / runtime if runtime > 0 and np.isfinite(ess_values[k]) else np.nan
        diagnostic_rows.append(
            {
                "sampler": sampler_name,
                "component": k,
                "posterior_mean": np.nanmean(trace[:, k]),
                "posterior_std": np.nanstd(trace[:, k]),
                "ess": ess_values[k],
                "acf_lag_lt_0.1": lag_values[k],
                "acf_lag1": lag1_values[k],
                "integrated_autocorr_time": tau_values[k],
                "ess_per_second": ess_per_second,
                "iterations_per_second": iterations_per_second,
                "settling_iteration": settling_values[k],
                "runtime_seconds": runtime,
                "cluster_size_final": counts[-1, k],
            }
        )

diagnostics_df = pd.DataFrame(diagnostic_rows)
diagnostics_path = output_dir / "q3_results_summary.csv"
diagnostics_df.to_csv(diagnostics_path, index=False)

print("\n" + "=" * 60)
print("SUMMARY TABLE")
print("=" * 60)
if diagnostics_df.empty:
    print("No diagnostics computed (trace columns empty).")
else:
    print(diagnostics_df.to_string(index=False))
print(f"\nSaved numerical results to {diagnostics_path}")

# Plot traces
fig, ax = plt.subplots(figsize=(10, 4))
for k in range(K):
    ax.plot(mu_blocked[:, k], alpha=0.7, label=f"mu_{k}")
ax.set_xlabel("Iteration")
ax.set_ylabel("Mean")
ax.set_title("Blocked Gibbs: Component Means")
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(output_dir / "blocked_means_trace.png", dpi=150)
plt.close()

fig, ax = plt.subplots(figsize=(10, 4))
for k in range(K):
    ax.plot(mu_collapsed[:, k], alpha=0.7, label=f"mu_{k}")
ax.set_xlabel("Iteration")
ax.set_ylabel("Mean")
ax.set_title("Collapsed Gibbs: Component Means")
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(output_dir / "collapsed_means_trace.png", dpi=150)
plt.close()

# Plot clustering
fig, ax = plt.subplots(figsize=(12, 4))
z_final = z_blocked[-1]
mu_final = mu_blocked[-1]
scatter = ax.scatter(X, np.zeros_like(X), c=z_final, cmap="tab10", alpha=0.6, s=50)
ax.scatter(mu_final, np.zeros_like(mu_final), c="red", marker="X", s=200, edgecolors="black", linewidths=2)
ax.set_xlabel("Data value")
ax.set_title("Inferred clustering")
ax.set_yticks([])
plt.colorbar(scatter, ax=ax, label="Cluster")
fig.suptitle("Blocked Gibbs: Final Clustering")
plt.tight_layout()
plt.savefig(output_dir / "blocked_clustering.png", dpi=150)
plt.close()

fig, ax = plt.subplots(figsize=(12, 4))
z_final = z_collapsed[-1]
mu_final = mu_collapsed[-1]
scatter = ax.scatter(X, np.zeros_like(X), c=z_final, cmap="tab10", alpha=0.6, s=50)
ax.scatter(mu_final, np.zeros_like(mu_final), c="red", marker="X", s=200, edgecolors="black", linewidths=2)
ax.set_xlabel("Data value")
ax.set_title("Inferred clustering")
ax.set_yticks([])
plt.colorbar(scatter, ax=ax, label="Cluster")
fig.suptitle("Collapsed Gibbs: Final Clustering")
plt.tight_layout()
plt.savefig(output_dir / "collapsed_clustering.png", dpi=150)
plt.close()

fig, ax = plt.subplots(figsize=(10, 4))
for k in range(K):
    acf = autocorr(mu_blocked[:, k])
    ax.plot(acf, marker="o", markersize=3, alpha=0.7, label=f"mu_{k}")
ax.axhline(y=0, color="k", linestyle="--", alpha=0.3)
ax.set_xlabel("Lag")
ax.set_ylabel("Autocorrelation")
ax.set_title("Blocked Gibbs: Autocorrelation (Means)")
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(output_dir / "blocked_means_acf.png", dpi=150)
plt.close()

fig, ax = plt.subplots(figsize=(10, 4))
for k in range(K):
    acf = autocorr(mu_collapsed[:, k])
    ax.plot(acf, marker="o", markersize=3, alpha=0.7, label=f"mu_{k}")
ax.axhline(y=0, color="k", linestyle="--", alpha=0.3)
ax.set_xlabel("Lag")
ax.set_ylabel("Autocorrelation")
ax.set_title("Collapsed Gibbs: Autocorrelation (Means)")
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(output_dir / "collapsed_means_acf.png", dpi=150)
plt.close()

# Plot comparison
fig, axes = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
axes[0].plot(mu_blocked[:, 0], alpha=0.7, color="blue")
axes[0].set_ylabel("mu_0")
axes[0].set_title("Blocked Gibbs")
axes[0].grid(True, alpha=0.3)
axes[1].plot(mu_collapsed[:, 0], alpha=0.7, color="orange")
axes[1].set_xlabel("Iteration")
axes[1].set_ylabel("mu_0")
axes[1].set_title("Collapsed Gibbs")
axes[1].grid(True, alpha=0.3)
fig.suptitle("Comparison: Component 0 Mean")
plt.tight_layout()
plt.savefig(output_dir / "comparison_mean0.png", dpi=150)
plt.close()

# Cluster counts
fig, ax = plt.subplots(figsize=(10, 4))
for k in range(K):
    counts = blocked_counts_matrix[:, k]
    ax.plot(counts, alpha=0.7, label=f"N_{k}")
ax.set_xlabel("Iteration")
ax.set_ylabel("Count")
ax.set_title("Blocked Gibbs: Cluster Sizes")
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(output_dir / "blocked_counts_trace.png", dpi=150)
plt.close()

fig, ax = plt.subplots(figsize=(10, 4))
for k in range(K):
    counts = collapsed_counts_matrix[:, k]
    ax.plot(counts, alpha=0.7, label=f"N_{k}")
ax.set_xlabel("Iteration")
ax.set_ylabel("Count")
ax.set_title("Collapsed Gibbs: Cluster Sizes")
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(output_dir / "collapsed_counts_trace.png", dpi=150)
plt.close()

# Comparison counts
fig, axes = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
counts_blocked = blocked_counts_matrix[:, 0]
counts_collapsed = collapsed_counts_matrix[:, 0]
axes[0].plot(counts_blocked, alpha=0.7, color="blue")
axes[0].set_ylabel("N_0")
axes[0].set_title("Blocked Gibbs")
axes[0].grid(True, alpha=0.3)
axes[1].plot(counts_collapsed, alpha=0.7, color="orange")
axes[1].set_xlabel("Iteration")
axes[1].set_ylabel("N_0")
axes[1].set_title("Collapsed Gibbs")
axes[1].grid(True, alpha=0.3)
fig.suptitle("Comparison: Component 0 Size")
plt.tight_layout()
plt.savefig(output_dir / "comparison_count0.png", dpi=150)
plt.close()

# Save summary
summary = pd.DataFrame({
    "component": [0, 1],
    "blocked_mean_posterior": blocked_mean_estimates,
    "blocked_mean_std": blocked_std_estimates,
    "collapsed_mean_posterior": collapsed_mean_estimates,
    "collapsed_mean_std": collapsed_std_estimates,
    "blocked_cluster_final": blocked_final_counts,
    "collapsed_cluster_final": collapsed_final_counts,
})
summary.to_csv(output_dir / "summary_statistics.csv", index=False)

print("\nSummary statistics saved")
print(summary)
print(f"\nAll figures saved to {output_dir}")
