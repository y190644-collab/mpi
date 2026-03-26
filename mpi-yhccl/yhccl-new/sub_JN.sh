#!/bin/bash
#SBATCH -N 1
#SBATCH -n 56
#SBATCH -t 12:00
#SBATCH -p G1Part_sce
#SBATCH --ntasks-per-node 56

srun --mpi=pmi2 -N 1 -n 56 ./build/test/allreduce