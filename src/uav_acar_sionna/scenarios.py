from __future__ import annotations

"""Scenario definitions for the UAV Sionna/ACAR simulations.

This module defines canonical UAV link scenarios (short/mid/far distances)
that can be used across both Sionna channel simulations and ACAR evaluations.
"""

from dataclasses import dataclass

from .config import UavScenarioConfig


@dataclass(frozen=True)
class ScenarioSet:
    """Container for the three canonical UAV distance cases."""

    short: UavScenarioConfig
    mid: UavScenarioConfig
    far: UavScenarioConfig


def default_scenarios() -> ScenarioSet:
    """Return the default (short/mid/far) UAV scenarios.

    These distances are chosen to span near-field, mid-range, and far-field
    UAV link conditions. Heights and RF parameters match typical 5G NR
    settings for UAV operations.

    Returns
    -------
    ScenarioSet
        Container with short, mid, and far scenario configurations.
    """
    short = UavScenarioConfig(
        distance_m=200.0,
        carrier_freq_ghz=3.5,
        bandwidth_hz=20e6,
        tx_power_dbm=30.0,
        noise_figure_db=5.0,
        seed=42,
    )
    mid = UavScenarioConfig(
        distance_m=500.0,
        carrier_freq_ghz=3.5,
        bandwidth_hz=20e6,
        tx_power_dbm=30.0,
        noise_figure_db=5.0,
        seed=43,
    )
    far = UavScenarioConfig(
        distance_m=1000.0,
        carrier_freq_ghz=3.5,
        bandwidth_hz=20e6,
        tx_power_dbm=30.0,
        noise_figure_db=5.0,
        seed=44,
    )
    return ScenarioSet(short=short, mid=mid, far=far)
