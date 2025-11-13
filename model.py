#!/usr/bin/env python3
"""
Kinetic Energy Analysis
Reads inputs from /ubik/inputs.json and writes outputs to /ubik/out
Performs computationally intensive Monte Carlo simulations (takes 3+ minutes)
"""

import json
import sys
import numpy as np
import time
from scipy import stats


def analyze_kinetic_energy(kinetic_energy: float, mass: float) -> dict:
    """
    Perform statistical analysis of kinetic energy using Monte Carlo simulations

    Args:
        kinetic_energy: Kinetic energy in Joules
        mass: Mass in kg

    Returns:
        Dictionary with analysis_result
    """
    print(f"\nStarting kinetic energy analysis...")
    print(f"Input kinetic energy: {kinetic_energy} J")
    print(f"Input mass: {mass} kg")

    # Calculate base velocity from KE = 0.5 * m * v^2
    base_velocity = np.sqrt(2 * kinetic_energy / mass)
    print(f"Derived velocity: {base_velocity:.4f} m/s")

    # Run Monte Carlo simulations with random perturbations
    # This is computationally intensive and will take 3+ minutes
    num_iterations = 10_000_000  # 10 million iterations
    batch_size = 100_000
    num_batches = num_iterations // batch_size

    print(f"\nRunning {num_iterations:,} Monte Carlo simulations...")
    print(f"Processing in {num_batches} batches of {batch_size:,}")

    start_time = time.time()

    results = []
    for batch in range(num_batches):
        # Generate random perturbations around the base velocity
        velocity_perturbations = np.random.normal(base_velocity, base_velocity * 0.1, batch_size)
        mass_perturbations = np.random.normal(mass, mass * 0.05, batch_size)

        # Calculate energy for each perturbed state
        simulated_energies = 0.5 * mass_perturbations * velocity_perturbations**2

        # Calculate deviation from original energy
        energy_deviations = np.abs(simulated_energies - kinetic_energy) / kinetic_energy

        # Store statistics for this batch
        batch_result = np.mean(energy_deviations)
        results.append(batch_result)

        if (batch + 1) % 10 == 0:
            elapsed = time.time() - start_time
            progress = (batch + 1) / num_batches * 100
            print(f"Progress: {progress:.1f}% ({batch + 1}/{num_batches} batches) - Elapsed: {elapsed:.1f}s")

    # Calculate final analysis score
    mean_deviation = np.mean(results)
    std_deviation = np.std(results)

    # Perform additional statistical tests
    print("\nPerforming statistical analysis...")

    # Chi-square test simulation
    chi_square_results = []
    for _ in range(1000):
        sample = np.random.choice(results, size=100)
        chi_stat = stats.chi2.ppf(0.95, len(sample))
        chi_square_results.append(chi_stat)

    chi_mean = np.mean(chi_square_results)

    # Calculate final composite score
    analysis_result = (1.0 - mean_deviation) * 1000 + chi_mean / 100

    elapsed_time = time.time() - start_time

    print(f"\nAnalysis complete!")
    print(f"Total runtime: {elapsed_time:.2f} seconds ({elapsed_time/60:.2f} minutes)")
    print(f"Mean deviation: {mean_deviation:.6f}")
    print(f"Std deviation: {std_deviation:.6f}")
    print(f"Chi-square mean: {chi_mean:.4f}")
    print(f"Final analysis result: {analysis_result:.4f}")

    return {
        "analysis_result": float(analysis_result)
    }


def main():
    try:
        # Read inputs from /ubik/inputs.json
        with open("/ubik/inputs.json", "r") as f:
            inputs = json.load(f)

        kinetic_energy = inputs.get("kinetic_energy")
        mass = inputs.get("mass")

        # Validate inputs
        if kinetic_energy is None or mass is None:
            raise ValueError("Both 'kinetic_energy' and 'mass' are required inputs")

        if not isinstance(kinetic_energy, (int, float)) or not isinstance(mass, (int, float)):
            raise ValueError("'kinetic_energy' and 'mass' must be numbers")

        if kinetic_energy < 0:
            raise ValueError("Kinetic energy cannot be negative")

        if mass <= 0:
            raise ValueError("Mass must be positive")

        # Perform analysis
        results = analyze_kinetic_energy(kinetic_energy, mass)

        # Write outputs to /ubik/out (required by Windmill integration)
        with open("/ubik/out", "w") as f:
            json.dump(results, f, indent=2)

        print(f"\n✓ Analysis complete: {results['analysis_result']:.4f}")

        sys.exit(0)

    except FileNotFoundError as e:
        print(f"Error: Could not find inputs file: {e}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in inputs: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
