#!/bin/bash
#SBATCH -N 128
#SBATCH -t 12:00
#SBATCH -p G1Part_sce
#SBATCH --ntasks-per-node 4

srun --mpi=pmi2 -N 128 -n 512 ./build/test/allreduce