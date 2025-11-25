#!/usr/bin/env python3
"""Run UAV link scenarios and export results.

This script:
1. Loads default UAV scenarios (short/mid/far)
2. Runs link estimation using Sionna backend
3. Exports results to JSON/CSV for analysis
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import List

from uav_acar_sionna.scenarios import default_scenarios
from uav_acar_sionna.sionna_backend import estimate_link_with_sionna_backend
from uav_acar_sionna.config import LinkResult


def run_all_scenarios(output_dir: Path) -> List[LinkResult]:
    """Run all default scenarios and return results.

    Parameters
    ----------
    output_dir : Path
        Directory where results will be saved.

    Returns
    -------
    List[LinkResult]
        Results for each scenario.
    """
    scenarios = default_scenarios()
    results = []

    print("=" * 60)
    print("UAV Link Scenario Evaluation")
    print("=" * 60)

    for name, scenario in [
        ("short", scenarios.short),
        ("mid", scenarios.mid),
        ("far", scenarios.far),
    ]:
        print(f"\n[{name.upper()}] Distance: {scenario.distance_m}m")
        print(f"  Carrier: {scenario.carrier_freq_ghz} GHz")
        print(f"  Bandwidth: {scenario.bandwidth_hz / 1e6:.1f} MHz")
        print(f"  TX Power: {scenario.tx_power_dbm} dBm")

        result = estimate_link_with_sionna_backend(scenario)
        results.append(result)

        print(f"  → SNR: {result.snr_db:.2f} dB")
        print(f"  → Throughput: {result.throughput_mbps:.2f} Mbps")
        if result.rsrp_dbm is not None:
            print(f"  → RSRP: {result.rsrp_dbm:.2f} dBm")

    return results


def export_results_json(results: List[LinkResult], output_path: Path) -> None:
    """Export results to JSON format.

    Parameters
    ----------
    results : List[LinkResult]
        Simulation results.
    output_path : Path
        Output JSON file path.
    """
    json_data = []
    for result in results:
        json_data.append({
            "scenario": {
                "distance_m": result.scenario.distance_m,
                "carrier_freq_ghz": result.scenario.carrier_freq_ghz,
                "bandwidth_hz": result.scenario.bandwidth_hz,
                "tx_power_dbm": result.scenario.tx_power_dbm,
                "noise_figure_db": result.scenario.noise_figure_db,
                "seed": result.scenario.seed,
            },
            "rsrp_dbm": result.rsrp_dbm,
            "snr_db": result.snr_db,
            "throughput_mbps": result.throughput_mbps,
            "backend": result.backend,
            "notes": result.notes,
        })

    with output_path.open("w") as f:
        json.dump(json_data, f, indent=2)

    print(f"\n✓ Results exported to: {output_path}")


def export_results_csv(results: List[LinkResult], output_path: Path) -> None:
    """Export results to CSV format.

    Parameters
    ----------
    results : List[LinkResult]
        Simulation results.
    output_path : Path
        Output CSV file path.
    """
    import csv

    with output_path.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "distance_m",
            "carrier_freq_ghz",
            "bandwidth_mhz",
            "tx_power_dbm",
            "snr_db",
            "throughput_mbps",
            "backend",
        ])

        for result in results:
            writer.writerow([
                result.scenario.distance_m,
                result.scenario.carrier_freq_ghz,
                result.scenario.bandwidth_hz / 1e6,
                result.scenario.tx_power_dbm,
                result.snr_db,
                result.throughput_mbps,
                result.backend,
            ])

    print(f"✓ Results exported to: {output_path}")


def main() -> None:
    """Main entry point for scenario runner."""
    parser = argparse.ArgumentParser(
        description="Run UAV link scenarios with Sionna backend"
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("data/phase1"),
        help="Output directory for results (default: data/phase1)",
    )
    parser.add_argument(
        "--format",
        choices=["json", "csv", "both"],
        default="both",
        help="Output format (default: both)",
    )
    args = parser.parse_args()

    # Create output directory
    args.output_dir.mkdir(parents=True, exist_ok=True)

    # Run scenarios
    results = run_all_scenarios(args.output_dir)

    # Export results
    if args.format in ("json", "both"):
        export_results_json(results, args.output_dir / "scenario_results.json")

    if args.format in ("csv", "both"):
        export_results_csv(results, args.output_dir / "scenario_results.csv")

    print("\n" + "=" * 60)
    print("Evaluation complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
