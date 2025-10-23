"""STCS 6701 Probabilistic Machine Learning HW1 package."""

from .config import ModelConfig
from .data import SyntheticMixture
from .diagnostics import (
    autocorrelation,
    compute_cluster_counts,
    compute_log_likelihood,
    compute_posterior_means,
    effective_sample_size,
    relabel_trace,
    summarize_traces,
)
from .gmm_blocked import BlockedGibbsSampler
from .gmm_collapsed import CollapsedSampler

__all__ = [
    "ModelConfig",
    "SyntheticMixture",
    "BlockedGibbsSampler",
    "CollapsedSampler",
    "compute_posterior_means",
    "compute_cluster_counts",
    "compute_log_likelihood",
    "autocorrelation",
    "effective_sample_size",
    "relabel_trace",
    "summarize_traces",
]
