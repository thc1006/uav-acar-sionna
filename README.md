# UAV–ACAR–Sionna

Production repository for UAV link simulations integrating Sionna, pyAerial, and ACAR.

## Overview

This repository provides:
- **Sionna Backend**: SISO Rayleigh + BPSK link simulation with TensorFlow
- **UAV Scenarios**: Configurable short/mid/far distance scenarios
- **ACAR Interface**: Integration stubs for NVIDIA pyAerial/ACAR
- **Runners**: CLI tools for batch scenario evaluation

## Project Structure

```
src/
├── sionna_link_minimal/       # Minimal SISO Rayleigh link estimator
│   ├── __init__.py
│   └── link_estimator.py      # Core TensorFlow simulation
└── uav_acar_sionna/           # Main package
    ├── __init__.py
    ├── config.py              # UavScenarioConfig, LinkResult
    ├── sionna_backend.py      # Friis SNR + Rayleigh channel bridge
    ├── scenarios.py           # Default scenario definitions
    └── aerial_interface.py    # pyAerial/ACAR integration stubs

scripts/
└── run_scenarios.py           # Batch scenario runner

tests/
├── test_link_estimator.py
└── test_sionna_backend.py
```

## Quick Start

```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install package
pip install -e .[dev]

# Run tests
pytest

# Run scenarios
python scripts/run_scenarios.py --output-dir data/phase1
```

## Installation Options

```bash
# Minimal (TensorFlow only)
pip install -e .

# With Sionna channel models
pip install -e .[sionna]

# Full installation
pip install -e .[all]

# Development (with pytest)
pip install -e .[dev]
```

## Usage

```python
from uav_acar_sionna import (
    UavScenarioConfig,
    estimate_link_with_sionna_backend,
    default_scenarios,
)

# Use default scenarios
scenarios = default_scenarios()
result = estimate_link_with_sionna_backend(scenarios.short)
print(f"SNR: {result.snr_db:.2f} dB, Throughput: {result.throughput_mbps:.2f} Mbps")

# Custom scenario
custom = UavScenarioConfig(distance_m=750.0, carrier_freq_ghz=3.5)
result = estimate_link_with_sionna_backend(custom)
```

## Next Steps

1. Replace Friis-based SNR with full Sionna 3GPP UMa channel
2. Implement pyAerial PUSCH link evaluation
3. Add SionnaRT ray-tracing scenarios
4. Integrate with ACAR test vectors
