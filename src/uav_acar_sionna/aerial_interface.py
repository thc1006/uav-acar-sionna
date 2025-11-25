from __future__ import annotations

"""Interface for NVIDIA pyAerial / ACAR integration.

This module provides functions to bridge Sionna-generated channel data
with NVIDIA's pyAerial cuPHY pipeline for realistic 5G NR link-level
simulations.

Phase 1 Implementation Notes
-----------------------------
- Mount Sionna-generated data into pyAerial container
- Use pyAerial's PUSCH link simulation APIs
- Export throughput/BLER metrics back to host

See NVIDIA's "Getting Started with pyAerial" documentation for:
- Container build instructions
- cuBB SDK installation
- pyAerial API reference
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Mapping


@dataclass
class PyAerialConfig:
    """Configuration for pyAerial container integration.

    Attributes
    ----------
    cubb_root : Path
        Path to the cuBB SDK installation on the host.
    test_vector_dir : Path
        Directory containing Sionna-exported channel/SNR data.
    results_dir : Path
        Directory where pyAerial will write KPI results (JSON/CSV).
    container_image : str
        Docker image name for pyAerial container.
    """

    cubb_root: Path
    test_vector_dir: Path
    results_dir: Path
    container_image: str = "nvidia/pyaerial:latest"


def run_pusch_link_eval(
    cfg: PyAerialConfig,
    scenarios: Mapping[str, Any],
) -> Mapping[str, Any]:
    """Run PUSCH link-level evaluation using pyAerial.

    This function:
    1. Prepares test vector directory with Sionna channel data
    2. Launches pyAerial container with appropriate volume mounts
    3. Executes PUSCH link simulation inside container
    4. Collects throughput/BLER metrics and returns results

    Parameters
    ----------
    cfg : PyAerialConfig
        Configuration for pyAerial integration.
    scenarios : Mapping[str, Any]
        Dictionary mapping scenario names to channel parameters.

    Returns
    -------
    Mapping[str, Any]
        Dictionary with keys:
        - 'throughput_mbps': Per-scenario throughput
        - 'bler': Block error rate
        - 'metadata': Simulation parameters

    Example
    -------
    >>> cfg = PyAerialConfig(
    ...     cubb_root=Path("/opt/cuBB"),
    ...     test_vector_dir=Path("data/phase1/channels"),
    ...     results_dir=Path("data/phase1/results"),
    ... )
    >>> scenarios = {"short": {...}, "mid": {...}, "far": {...}}
    >>> results = run_pusch_link_eval(cfg, scenarios)

    Notes
    -----
    Implementation requires:
    - Docker with NVIDIA container runtime
    - pyAerial container image
    - Mounted volumes for data exchange
    - cuPHY libraries in container

    Example pyAerial evaluation script (container-side):
    ```python
    from aerial.phy.pusch import PUSCHTransmitter, PUSCHReceiver
    from aerial.phy.channel import apply_channel_from_file

    tx_config = {
        'num_prbs': 52,
        'mcs_table': 1,
        'mcs_index': 16,
        'num_layers': 1,
        'dmrs_config_type': 1,
    }

    tx = PUSCHTransmitter(**tx_config)
    rx = PUSCHReceiver(**tx_config)

    # Load Sionna channel data
    channel_data = load_sionna_channel("test_vectors/short.npz")

    # Run simulation
    transport_blocks = tx.generate_tb(payload_size=1024)
    channel_output = apply_channel_from_file(transport_blocks, channel_data)
    decoded = rx.decode(channel_output)

    # Compute metrics
    bler = compute_bler(decoded, transport_blocks)
    throughput = compute_throughput(bler, mcs_index, num_prbs)
    ```
    """
    raise NotImplementedError(
        "pyAerial integration requires Docker container setup. "
        "See NVIDIA pyAerial documentation for implementation details."
    )


def export_sionna_to_pyaerial_format(
    channel_coeffs: Any,
    output_path: Path,
) -> None:
    """Export Sionna channel coefficients to pyAerial-compatible format.

    Converts Sionna channel tensors (path gains, delays) into the format
    expected by pyAerial's channel replay functionality.

    Parameters
    ----------
    channel_coeffs : Any
        Sionna channel coefficients (a, tau) from UMa/RMa channel model.
    output_path : Path
        Output file path (.npz or .h5 format).

    Notes
    -----
    pyAerial expects channel data in specific structure:
    - Path gains: complex64 array [num_paths, num_rx, num_tx]
    - Path delays: float32 array [num_paths]
    - Doppler shifts: float32 array [num_paths]
    """
    raise NotImplementedError(
        "Implement Sionna → pyAerial channel format conversion."
    )
