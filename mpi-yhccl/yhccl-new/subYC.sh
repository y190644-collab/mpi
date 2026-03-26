#!/bin/bash
#SBATCH -p q_amd_share
#SBATCH -N 1
#SBATCH -n 128
#  1SBATCH -w  bn400
# export IMPI_FABRICS=dapl
# export IMPI_FABRICS=shm

Bench_allreduce=/home/export/base/ycsc_xuew/xuew/online1/huanghp-tmp/JintaoPeng/osu-micro-benchmarks-6.2/c/mpi/collective/osu_allreduce_impi
# Bench_allreduce=/home/export/base/ycsc_xuew/xuew/online1/huanghp-tmp/JintaoPeng/osu-micro-benchmarks-6.2/c/mpi/collective/osu_allreduce_ompi_icc

#原生MPI性能
mpirun -n 128 $Bench_allreduce -m 65536:268435456
export LD_PRELOAD=/home/export/base/ycsc_xuew/xuew/online1/huanghp-tmp/JintaoPeng/yhccl-independent/build/lib/libyhccl.so
# mpirun -n 128 ./build/test/allreduce

#YHCCL性能
mpirun -n 128 $Bench_allreduce -m 65536:268435456


#YHCCL 正确性检查
mpirun -n 128 $Bench_allreduce -m 65536:268435456 -c
