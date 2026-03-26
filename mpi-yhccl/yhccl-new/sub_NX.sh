#!/bin/bash
#SBATCH -N 32
#SBATCH -n 128
#SBATCH -t 12:00
#SBATCH --ntasks-per-node 4
#1SBATCH -w ia0407
#1 ia0407   
#rm slurm*
#module purge
#module load mpi/intel/17.0.7-public3
#module load mpi/openmpi/4.1.0-icc20-public3
#module load  mpich/3.1.4_gcc8.1.0-wjl-public3
#module load mpi/mvapich2/network-fenggl-public3
# export PATH=/public3/home/sc53841/yhccl/build/test:$PATH
# procname=reduce
# procname=./build/test/Reducescatter
# procname=./build/test/allreduce
# mpiexec -n 32 $procname
# mpiexec -n 48 ./build/test/allreduce
for((loop=0;loop<=1;loop++))
do
# mpiexec -n 128 ./build/test/osu_allreduce -m 1048576:134217728
# sleep 2

export LD_PRELOAD=/public1/home/scfa0319/pjt/yhccl-new/build/lib/libyhccl.so
mpiexec -n 128 ./build/test/osu_allreduce -m 1048576:134217728

done
# mpiexec -n 48 ./build/test/reducescatter
# mpiexec -n 48 ./build/test/reduce

# for((i=0;i<=10;i++))
# do
#     cat slurm*
# done
# mpirun --mca btl self,vader,openib -np 64 $procname
#mpirun --mca btl self,vader,openib -np 64 bcast
#lscpu
#numactl -H
