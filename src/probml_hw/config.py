"""Configuration objects for the Gaussian mixture models."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence


@dataclass
class ModelConfig:
    """Holds prior hyperparameters and metadata for the fixed-variance GMM."""

    num_components: int
    component_variances: Sequence[float]
    prior_mean: float
    prior_variance: float
    random_seed: int = 1

    def __post_init__(self) -> None:
        if self.num_components < 1:
            msg = "num_components must be at least 1"
            raise ValueError(msg)
        if len(self.component_variances) != self.num_components:
            msg = "component_variances length must match num_components"
            raise ValueError(msg)
        for idx, var in enumerate(self.component_variances):
            if var <= 0:
                msg = f"component variance at index {idx} must be positive"
                raise ValueError(msg)
        if self.prior_variance <= 0:
            msg = "prior_variance must be positive"
            raise ValueError(msg)
