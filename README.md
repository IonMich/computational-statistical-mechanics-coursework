# Computational Statistical Mechanics Coursework

This repository preserves my implementation-heavy coursework from *Statistical Mechanics: Algorithms and Computations*. The code is organized by topic so readers can quickly see the numerical methods covered: Monte Carlo sampling, Markov chains, hard-disk simulations, quantum path integrals, Bose-gas/BEC simulations, Ising models, and simulated annealing.

The scripts are intentionally close to the recovered 2015 coursework versions. They are not presented as a modern Python package; they are an evidence archive for numerical/statistical-physics implementation work.

## Repository Layout

- `code/`: Python scripts grouped by computational/statistical-mechanics topic.
- `generated_data/`: small generated configuration/result files preserved from the coursework archive.
- `COURSEWORK_MAP.md`: mapping from topic/module area to the recovered scripts.
- `requirements.txt`: approximate scientific Python dependencies used by the scripts.

## Reading Notes

- Many scripts use Python 2 era syntax, especially bare `print` statements.
- Original filenames are preserved where possible so they can be traced back to the recovered coursework archive.
- Some files contain IDE-generated headers from my old laptop account; those headers are left unchanged as part of preserving the recovered code.
- This repository focuses on source code and generated data. Saved course web pages, PDFs, screenshots, and certificate files are not included here.

## High-Level Topic Map

| Topic area | Directory | Representative contents |
| --- | --- | --- |
| Sampling and Markov chains | `code/01_sampling_and_markov_chains/` | direct vs Markov estimates of pi, finite-state random walks, transition matrices |
| Hard disks and event sampling | `code/02_hard_disks_and_event_sampling/` | direct disk placement, Markov disks, wall-collision timing, disk configurations |
| High-dimensional sampling | `code/04_high_dimensional_sampling/` | random walks in high-dimensional spheres, volume-ratio estimates |
| Density matrices | `code/05_density_matrices/` | harmonic and anharmonic density matrices, matrix squaring, perturbative partition sums |
| Quantum path integrals | `code/06_path_integrals/` | path sampling, Levy construction, free/harmonic/anharmonic paths |
| Bose gas and BEC simulations | `code/07_bose_gas_and_bec/` | bosonic permutation cycles, harmonic traps, 3D and anisotropic Bose-gas configurations |
| Ising model | `code/08_ising_model/` | local Metropolis updates, cluster updates, spin configurations and comparisons |
| Simulated annealing | `code/09_simulated_annealing/` | multimodal sampling, energy minimization, sphere packing, traveling-salesman examples |
| Final exam mixed topics | `code/final_exam_mixed_topics/` | short exam scripts spanning random walks, permutations, Markov sampling, hard disks, Ising-like spins, and annealing |

## Context

The original course was Werner Krauth's *Statistical Mechanics: Algorithms and Computations* on Coursera/ENS. I completed the course in 2015-2016 and later recovered the code from an archived laptop backup.
