"""Bernoulli Mixture Model for binary voting data.

This module implements both blocked and collapsed Gibbs samplers for a
Bernoulli mixture model, suitable for analyzing senate voting patterns.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, Tuple

import numpy as np


@dataclass
class BernoulliMixtureConfig:
    """Configuration for Bernoulli mixture model."""

    num_components: int
    num_features: int
    alpha_prior: np.ndarray  # Dirichlet prior for mixture weights
    beta_prior_a: float = 1.0  # Beta prior parameter a for success probabilities
    beta_prior_b: float = 1.0  # Beta prior parameter b for success probabilities
    random_seed: int = 42


@dataclass
class BlockedBernoulliState:
    """State for blocked Gibbs sampler."""

    assignments: np.ndarray  # (N,) cluster assignments
    weights: np.ndarray  # (K,) mixture weights
    probs: np.ndarray  # (K, D) success probabilities for each component and feature


@dataclass
class CollapsedBernoulliState:
    """State for collapsed Gibbs sampler."""

    assignments: np.ndarray  # (N,) cluster assignments


class BlockedBernoulliGibbs:
    """Blocked Gibbs sampler for Bernoulli mixture model.

    Model:
        π ~ Dir(α₁, ..., αₖ)
        zᵢ | π ~ Cat(π)
        θₖⱼ ~ Beta(a, b) for each component k and feature j
        xᵢⱼ | zᵢ=k, θₖ ~ Bernoulli(θₖⱼ)
    """

    def __init__(self, config: BernoulliMixtureConfig) -> None:
        self.config = config

    def initialize(
        self,
        data: np.ndarray,
        rng: np.random.Generator | None = None
    ) -> BlockedBernoulliState:
        """Initialize sampler state."""
        if rng is None:
            rng = np.random.default_rng(self.config.random_seed)

        N, D = data.shape
        K = self.config.num_components

        # Random initial assignments
        assignments = rng.integers(0, K, size=N)

        # Initialize weights uniformly
        weights = np.ones(K) / K

        # Initialize probabilities with small random perturbations around 0.5
        probs = 0.5 + rng.normal(0, 0.1, size=(K, D))
        probs = np.clip(probs, 0.01, 0.99)

        return BlockedBernoulliState(
            assignments=assignments,
            weights=weights,
            probs=probs
        )

    def step(
        self,
        data: np.ndarray,
        state: BlockedBernoulliState,
        rng: np.random.Generator | None = None
    ) -> BlockedBernoulliState:
        """Single Gibbs sampling iteration."""
        if rng is None:
            rng = np.random.default_rng()

        N, D = data.shape
        K = self.config.num_components

        assignments = state.assignments.copy()
        weights = state.weights.copy()
        probs = state.probs.copy()

        # Update assignments given weights and probs
        for i in range(N):
            log_probs = self._compute_assignment_log_probs(
                data[i], weights, probs
            )
            normalized_probs = self._normalize_log_probs(log_probs)
            assignments[i] = rng.choice(K, p=normalized_probs)

        # Update weights given assignments
        counts = np.bincount(assignments, minlength=K)
        weights = rng.dirichlet(self.config.alpha_prior + counts)

        # Update probs given assignments and data
        for k in range(K):
            mask = assignments == k
            if mask.sum() > 0:
                cluster_data = data[mask]
                # Beta posterior: Beta(a + successes, b + failures)
                successes = cluster_data.sum(axis=0)
                failures = mask.sum() - successes
                probs[k] = rng.beta(
                    self.config.beta_prior_a + successes,
                    self.config.beta_prior_b + failures
                )
            else:
                # Sample from prior if cluster is empty
                probs[k] = rng.beta(
                    self.config.beta_prior_a,
                    self.config.beta_prior_b,
                    size=D
                )

        return BlockedBernoulliState(
            assignments=assignments,
            weights=weights,
            probs=probs
        )

    def run(
        self,
        data: np.ndarray,
        num_iters: int,
        burn_in: int = 0,
        rng: np.random.Generator | None = None
    ) -> Dict[str, np.ndarray]:
        """Run Gibbs sampler for multiple iterations."""
        if rng is None:
            rng = np.random.default_rng()

        state = self.initialize(data, rng)

        assignments_trace = []
        weights_trace = []
        probs_trace = []

        for iteration in range(num_iters):
            state = self.step(data, state, rng)

            if iteration >= burn_in:
                assignments_trace.append(state.assignments.copy())
                weights_trace.append(state.weights.copy())
                probs_trace.append(state.probs.copy())

        return {
            "assignments": np.array(assignments_trace),
            "weights": np.array(weights_trace),
            "probs": np.array(probs_trace)
        }

    def _compute_assignment_log_probs(
        self,
        x: np.ndarray,
        weights: np.ndarray,
        probs: np.ndarray
    ) -> np.ndarray:
        """Compute log p(z_i = k | x_i, weights, probs) up to constant."""
        K = self.config.num_components
        log_probs = np.log(weights)  # log π_k

        for k in range(K):
            # log p(x_i | z_i = k, θ_k) = Σ_j [x_ij log θ_kj + (1-x_ij) log(1-θ_kj)]
            log_likelihood = (
                x * np.log(probs[k] + 1e-10) +
                (1 - x) * np.log(1 - probs[k] + 1e-10)
            ).sum()
            log_probs[k] += log_likelihood

        return log_probs

    @staticmethod
    def _normalize_log_probs(log_probs: np.ndarray) -> np.ndarray:
        """Convert log probabilities to normalized probabilities."""
        max_log = np.max(log_probs)
        exp_probs = np.exp(log_probs - max_log)
        return exp_probs / exp_probs.sum()


class CollapsedBernoulliGibbs:
    """Collapsed Gibbs sampler for Bernoulli mixture model.

    Integrates out θ (component probabilities) analytically.
    """

    def __init__(self, config: BernoulliMixtureConfig) -> None:
        self.config = config

    def initialize(
        self,
        data: np.ndarray,
        rng: np.random.Generator | None = None
    ) -> CollapsedBernoulliState:
        """Initialize sampler state."""
        if rng is None:
            rng = np.random.default_rng(self.config.random_seed)

        N = data.shape[0]
        K = self.config.num_components

        assignments = rng.integers(0, K, size=N)

        return CollapsedBernoulliState(assignments=assignments)

    def step(
        self,
        data: np.ndarray,
        state: CollapsedBernoulliState,
        rng: np.random.Generator | None = None
    ) -> CollapsedBernoulliState:
        """Single collapsed Gibbs sampling iteration."""
        if rng is None:
            rng = np.random.default_rng()

        N, D = data.shape
        K = self.config.num_components

        assignments = state.assignments.copy()

        # Precompute cluster statistics
        counts, successes = self._compute_cluster_stats(data, assignments, K, D)

        # Update each assignment
        for i in range(N):
            old_k = assignments[i]

            # Remove observation i from statistics
            counts[old_k] -= 1
            successes[old_k] -= data[i]

            # Compute predictive probabilities for each cluster
            log_probs = self._compute_collapsed_log_probs(
                data[i], counts, successes, D
            )
            normalized_probs = self._normalize_log_probs(log_probs)

            # Sample new assignment
            new_k = rng.choice(K, p=normalized_probs)
            assignments[i] = new_k

            # Add observation i to new cluster statistics
            counts[new_k] += 1
            successes[new_k] += data[i]

        return CollapsedBernoulliState(assignments=assignments)

    def run(
        self,
        data: np.ndarray,
        num_iters: int,
        burn_in: int = 0,
        rng: np.random.Generator | None = None
    ) -> Dict[str, np.ndarray]:
        """Run collapsed Gibbs sampler."""
        if rng is None:
            rng = np.random.default_rng()

        state = self.initialize(data, rng)

        assignments_trace = []

        for iteration in range(num_iters):
            state = self.step(data, state, rng)

            if iteration >= burn_in:
                assignments_trace.append(state.assignments.copy())

        return {
            "assignments": np.array(assignments_trace)
        }

    def _compute_cluster_stats(
        self,
        data: np.ndarray,
        assignments: np.ndarray,
        K: int,
        D: int
    ) -> Tuple[np.ndarray, np.ndarray]:
        """Compute cluster counts and success counts per feature."""
        counts = np.zeros(K, dtype=int)
        successes = np.zeros((K, D), dtype=int)

        for k in range(K):
            mask = assignments == k
            counts[k] = mask.sum()
            if counts[k] > 0:
                successes[k] = data[mask].sum(axis=0)

        return counts, successes

    def _compute_collapsed_log_probs(
        self,
        x: np.ndarray,
        counts: np.ndarray,
        successes: np.ndarray,
        D: int
    ) -> np.ndarray:
        """Compute collapsed predictive log probabilities.

        For Beta-Bernoulli model, the predictive probability is:
        p(x | D_{k,-i}) = ∏_j (a + m_j) / (a + b + n) for x_j = 1
                              (b + n - m_j) / (a + b + n) for x_j = 0

        where m_j = number of successes for feature j in cluster k
              n = total count in cluster k
        """
        K = self.config.num_components
        a = self.config.beta_prior_a
        b = self.config.beta_prior_b

        log_probs = np.zeros(K)

        for k in range(K):
            n_k = counts[k]
            m_k = successes[k]

            # Mixture weight contribution (collapsed Dirichlet-Categorical)
            log_weight = math.log(self.config.alpha_prior[k] + n_k)

            # Predictive likelihood for each feature
            log_likelihood = 0.0
            for j in range(D):
                if x[j] == 1:
                    # P(x_j = 1 | cluster k data)
                    log_likelihood += math.log(a + m_k[j]) - math.log(a + b + n_k)
                else:
                    # P(x_j = 0 | cluster k data)
                    log_likelihood += math.log(b + n_k - m_k[j]) - math.log(a + b + n_k)

            log_probs[k] = log_weight + log_likelihood

        return log_probs

    @staticmethod
    def _normalize_log_probs(log_probs: np.ndarray) -> np.ndarray:
        """Convert log probabilities to normalized probabilities."""
        max_log = np.max(log_probs)
        exp_probs = np.exp(log_probs - max_log)
        return exp_probs / exp_probs.sum()
