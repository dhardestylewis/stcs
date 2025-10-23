"""Diagnostic utilities for Gibbs sampler traces."""

from __future__ import annotations

from typing import Dict, Tuple

import numpy as np


def compute_posterior_means(
    assignments_trace: np.ndarray,
    data: np.ndarray,
    num_components: int,
) -> np.ndarray:
    """Compute posterior mean estimates for each component from assignment trace.

    Args:
        assignments_trace: (n_samples, n_data) array of cluster assignments
        data: (n_data,) array of observations
        num_components: Number of mixture components

    Returns:
        (n_samples, num_components) array of estimated means
    """
    n_samples = assignments_trace.shape[0]
    means = np.zeros((n_samples, num_components))

    for t in range(n_samples):
        assignments = assignments_trace[t]
        for k in range(num_components):
            mask = assignments == k
            if mask.sum() > 0:
                means[t, k] = data[mask].mean()
            else:
                means[t, k] = np.nan

    return means


def compute_cluster_counts(
    assignments_trace: np.ndarray,
    num_components: int,
) -> np.ndarray:
    """Compute cluster sizes over time.

    Args:
        assignments_trace: (n_samples, n_data) array of cluster assignments
        num_components: Number of mixture components

    Returns:
        (n_samples, num_components) array of cluster sizes
    """
    n_samples = assignments_trace.shape[0]
    counts = np.zeros((n_samples, num_components), dtype=int)

    for t in range(n_samples):
        counts[t] = np.bincount(assignments_trace[t], minlength=num_components)

    return counts


def compute_log_likelihood(
    data: np.ndarray,
    means: np.ndarray,
    variances: np.ndarray,
    weights: np.ndarray | None = None,
) -> float:
    """Compute log-likelihood of data under a Gaussian mixture.

    Args:
        data: (n_data,) array of observations
        means: (num_components,) array of component means
        variances: (num_components,) array of component variances
        weights: (num_components,) array of mixing weights (default: uniform)

    Returns:
        Log-likelihood value
    """
    num_components = len(means)

    if weights is None:
        weights = np.ones(num_components) / num_components
    else:
        weights = np.asarray(weights)
        weights = weights / weights.sum()

    # Compute likelihood for each component: (n_data, num_components)
    diff = data[:, np.newaxis] - means[np.newaxis, :]
    log_det = -0.5 * np.log(2.0 * np.pi * variances[np.newaxis, :])
    quad = -0.5 * (diff ** 2) / variances[np.newaxis, :]
    log_component_probs = log_det + quad + np.log(weights[np.newaxis, :])

    # Log-sum-exp trick for numerical stability
    max_log_prob = np.max(log_component_probs, axis=1, keepdims=True)
    log_likelihood = np.sum(
        max_log_prob.ravel() + np.log(np.sum(np.exp(log_component_probs - max_log_prob), axis=1))
    )

    return log_likelihood


def autocorrelation(x: np.ndarray, max_lag: int = 50) -> np.ndarray:
    """Compute autocorrelation function for a 1D time series.

    Args:
        x: (n_samples,) array
        max_lag: Maximum lag to compute

    Returns:
        (max_lag + 1,) array of autocorrelations
    """
    x = np.asarray(x)
    x = x - x.mean()

    # Variance
    c0 = np.dot(x, x) / len(x)

    # Autocorrelations
    acf = np.zeros(max_lag + 1)
    acf[0] = 1.0

    for lag in range(1, max_lag + 1):
        if lag < len(x):
            c_lag = np.dot(x[:-lag], x[lag:]) / len(x)
            acf[lag] = c_lag / c0 if c0 > 0 else 0.0

    return acf


def effective_sample_size(x: np.ndarray, max_lag: int = 50) -> float:
    """Compute effective sample size using autocorrelation.

    Args:
        x: (n_samples,) array
        max_lag: Maximum lag for ACF computation

    Returns:
        Effective sample size estimate
    """
    acf = autocorrelation(x, max_lag=max_lag)

    # Sum positive autocorrelations
    tau = 1.0 + 2.0 * np.sum(acf[1:][acf[1:] > 0])

    n = len(x)
    ess = n / tau if tau > 0 else n

    return ess


def relabel_trace(
    assignments_trace: np.ndarray,
    reference_assignments: np.ndarray,
) -> np.ndarray:
    """Relabel cluster assignments to match a reference labeling.

    Useful for addressing label switching in MCMC output.

    Args:
        assignments_trace: (n_samples, n_data) array of cluster assignments
        reference_assignments: (n_data,) reference labeling

    Returns:
        Relabeled assignments trace
    """
    n_samples, n_data = assignments_trace.shape
    num_components = reference_assignments.max() + 1

    relabeled = np.zeros_like(assignments_trace)

    for t in range(n_samples):
        current = assignments_trace[t]

        # Build confusion matrix
        confusion = np.zeros((num_components, num_components), dtype=int)
        for i in range(n_data):
            confusion[reference_assignments[i], current[i]] += 1

        # Find best permutation (greedy matching)
        mapping = {}
        for _ in range(num_components):
            i, j = np.unravel_index(confusion.argmax(), confusion.shape)
            mapping[j] = i
            confusion[i, :] = -1
            confusion[:, j] = -1

        # Apply mapping
        for k_old, k_new in mapping.items():
            relabeled[t][current == k_old] = k_new

    return relabeled


def summarize_traces(traces: Dict[str, np.ndarray]) -> Dict[str, Dict[str, np.ndarray]]:
    """Compute summary statistics for trace arrays.

    Args:
        traces: Dictionary with trace arrays (e.g., from sampler.run())

    Returns:
        Dictionary with summary statistics (mean, std, quantiles)
    """
    summary = {}

    for key, trace in traces.items():
        cleaned = np.asarray(trace, dtype=float)
        if cleaned.ndim == 1:
            summary[key] = {
                "mean": np.nanmean(cleaned),
                "std": np.nanstd(cleaned),
                "q05": np.nanpercentile(cleaned, 5),
                "q50": np.nanpercentile(cleaned, 50),
                "q95": np.nanpercentile(cleaned, 95),
            }
        elif cleaned.ndim == 2:
            # Per-component or per-observation summaries
            summary[key] = {
                "mean": np.nanmean(cleaned, axis=0),
                "std": np.nanstd(cleaned, axis=0),
                "q05": np.nanpercentile(cleaned, 5, axis=0),
                "q50": np.nanpercentile(cleaned, 50, axis=0),
                "q95": np.nanpercentile(cleaned, 95, axis=0),
            }
        else:
            # Higher-dimensional traces - just compute mean
            summary[key] = {"mean": np.nanmean(cleaned, axis=0)}

    return summary
