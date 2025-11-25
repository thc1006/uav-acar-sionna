"""UAV-ACAR-Sionna integration package.

This package provides:
- UAV scenario definitions and configurations
- Sionna backend for link-level simulations
- pyAerial/ACAR interface (Phase 1 stub)
- Test runners and utilities
"""

from .config import UavScenarioConfig, LinkResult
from .sionna_backend import estimate_link_with_sionna_backend, scenario_to_link_config
from .scenarios import ScenarioSet, default_scenarios

__all__ = [
    "UavScenarioConfig",
    "LinkResult",
    "estimate_link_with_sionna_backend",
    "scenario_to_link_config",
    "ScenarioSet",
    "default_scenarios",
]

__version__ = "1.0.0"
