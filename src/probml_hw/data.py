"""Utilities for constructing datasets used in the homework."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Sequence

import numpy as np


@dataclass
class SyntheticMixture:
    """Generates synthetic observations from a fixed-variance Gaussian mixture."""

    means: Sequence[float]
    variances: Sequence[float]
    weights: Sequence[float]

    def __post_init__(self) -> None:
        means = np.asarray(self.means, dtype=float)
        variances = np.asarray(self.variances, dtype=float)
        weights = np.asarray(self.weights, dtype=float)
        num_components = len(means)
        if num_components == 0:
            msg = "mixture must contain at least one component"
            raise ValueError(msg)
        if len(variances) != num_components or len(weights) != num_components:
            msg = "means, variances, and weights must share the same length"
            raise ValueError(msg)
        if np.any(variances <= 0):
            msg = "variances must be strictly positive"
            raise ValueError(msg)
        if np.any(weights < 0):
            msg = "weights must be non-negative"
            raise ValueError(msg)
        if weights.sum() == 0:
            msg = "weights must sum to a positive value"
            raise ValueError(msg)

    def sample(self, size: int, rng: np.random.Generator | None = None) -> Dict[str, np.ndarray]:
        if rng is None:
            rng = np.random.default_rng()
        weights = np.asarray(self.weights, dtype=float)
        weights = weights / weights.sum()
        means = np.asarray(self.means, dtype=float)
        variances = np.asarray(self.variances, dtype=float)
        if size <= 0:
            msg = "size must be positive"
            raise ValueError(msg)
        component_ids = rng.choice(len(means), size=size, p=weights)
        data = rng.normal(loc=means[component_ids], scale=np.sqrt(variances[component_ids]))
        return {
            "x": data,
            "z": component_ids.astype(int),
        }
