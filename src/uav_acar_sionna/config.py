
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class UavScenarioConfig:
    """High-level scenario description for a single UAV link.

    This is deliberately simple and intended as a placeholder for
    your real ACAR TestVector mapping.

    Attributes
    ----------
    distance_m : float
        3D distance between gNB (TX) and UAV (RX) in meters.
    carrier_freq_ghz : float
        Carrier frequency in GHz.
    bandwidth_hz : float
        System bandwidth in Hz (used to convert spectral efficiency
        into Mbps in the backend).
    tx_power_dbm : float
        Transmit power at gNB, in dBm.
    noise_figure_db : float
        Receiver noise figure in dB.
    seed : int
        Random seed to keep simulations reproducible.
    """
    distance_m: float
    carrier_freq_ghz: float = 3.5
    bandwidth_hz: float = 20e6
    tx_power_dbm: float = 30.0
    noise_figure_db: float = 5.0
    seed: int = 42


@dataclass
class LinkResult:
    """Minimal container for link-level KPIs.

    Attributes
    ----------
    scenario : UavScenarioConfig
        Scenario that was simulated.
    rsrp_dbm : Optional[float]
        Reference signal received power in dBm (if available).
    snr_db : float
        SNR at the receiver, in dB (echo of config or derived).
    throughput_mbps : float
        Estimated user throughput in Mbps.
    backend : str
        Name of the backend used (e.g., 'sionna_minimal').
    notes : Optional[str]
        Free-form notes (e.g., modeling assumptions).
    """
    scenario: UavScenarioConfig
    rsrp_dbm: Optional[float]
    snr_db: float
    throughput_mbps: float
    backend: str
    notes: Optional[str] = None
