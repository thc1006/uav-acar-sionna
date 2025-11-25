
# CLAUDE.md — UAV–ACAR–Sionna Phase 1

This project is designed to be used with Claude Code as an
iterative backend for link-level experiments.

## Primary tasks for Claude Code

1. Backend evolution
   - Refine `uav_acar_sionna.sionna_backend.scenario_to_link_config`
     to better approximate realistic link budgets (including MCS,
     code rate, and antenna gains).
   - Replace the internal Rayleigh+BPSK toy model with real Sionna,
     pyAerial, or ACAR channels while keeping the public function
     `estimate_link_with_sionna_backend(UavScenarioConfig) -> LinkResult`.

2. Testing and validation
   - Extend `tests/test_sionna_backend.py` with:
     - Corner cases (very near and very far UAV distances).
     - Sensitivity to transmit power, bandwidth, and noise figure.
   - Maintain fast-running tests that can execute quickly on CPU so
     that `pytest` can be run on every commit.

3. Experiment logging
   - Add a simple experiment runner (for example `scripts/run_scenarios.py`)
     that:
     - Sweeps UAV distance, angle, and carrier frequency.
     - Stores `LinkResult` objects to disk as JSON or CSV.
     - Prints a short table summary for quick inspection.

## Expected commands to be recorded

Please keep track of all commands used during development, including:

- Environment setup
  - `python -m venv .venv`
  - `source .venv/bin/activate` (or Windows equivalent)
  - `pip install -e .[dev]`
- Test runs
  - `pytest`
  - `pytest tests/test_sionna_backend.py -k "monotonicity"`
- Any custom scripts
  - `python scripts/run_scenarios.py` (once created)

These commands can be collected into a `DEVELOPMENT_LOG.md` or in your
own external lab notebook.
