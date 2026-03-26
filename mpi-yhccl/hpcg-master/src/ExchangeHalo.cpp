
//@HEADER
// ***************************************************
//
// HPCG: High Performance Conjugate Gradient Benchmark
//
// Contact:
// Michael A. Heroux ( maherou@sandia.gov)
// Jack Dongarra     (dongarra@eecs.utk.edu)
// Piotr Luszczek    (luszczek@eecs.utk.edu)
//
// ***************************************************
//@HEADER

/*!
 @file ExchangeHalo.cpp

 HPCG routine
 */

// Compile this routine only if running with MPI
#ifndef HPCG_NO_MPI
#include <mpi.h>
#include "Geometry.hpp"
#include "ExchangeHalo.hpp"
#include <cstdlib>
#include <map>
#include <vector>
#include <unordered_set>
/*!
  Communicates data that is at the border of the part of the domain assigned to this processor.

  @param[in]    A The known system matrix
  @param[inout] x On entry: the local vector entries followed by entries to be communicated; on exit: the vector with non-local entries updated by other processors
 */

double PJT_TIME_ExchangeHalo =0.0;
static int pcount = 0;
std::map<const void *,int> matrix_neighbors_ct;
std::vector<int> PJTneighbors;
bool pjt_flag = false;
void ExchangeHalo(const SparseMatrix & A, Vector & x) {

  const void *p = &A;
  // if(matrix_neighbors_ct.find(p)==matrix_neighbors_ct.end())
  // {
  //   matrix_neighbors_ct[p]=pcount++;
  // }
  // Extract Matrix pieces
  local_int_t localNumberOfRows = A.localNumberOfRows;
  int num_neighbors = A.numberOfSendNeighbors;
  local_int_t * receiveLength = A.receiveLength;
  local_int_t * sendLength = A.sendLength;
  int * neighbors = A.neighbors;
  double * sendBuffer = A.sendBuffer;
  local_int_t totalToBeSent = A.totalToBeSent;
  local_int_t * elementsToSend = A.elementsToSend;

  double * const xv = x.values;

  int size, rank; // Number of MPI processes, My process ID
  MPI_Comm_size(MPI_COMM_WORLD, &size);
  MPI_Comm_rank(MPI_COMM_WORLD, &rank);

  //
  //  first post receives, these are immediate receives
  //  Do not wait for result to come, will do that at the
  //  wait call below.
  //

  int MPI_MY_TAG = 99;

  MPI_Request * request = new MPI_Request[num_neighbors];

  //
  // Externals are at end of locals
  //
  double * x_external = (double *) xv + localNumberOfRows;

  double startT= MPI_Wtime();
  // Post receives first
  // TODO: Thread this loop
  for (int i = 0; i < num_neighbors; i++) {
    local_int_t n_recv = receiveLength[i];
    MPI_Irecv(x_external, n_recv, MPI_DOUBLE, neighbors[i], MPI_MY_TAG, MPI_COMM_WORLD, request+i);
    x_external += n_recv;
  }


  //
  // Fill up send buffer
  //

  // TODO: Thread this loop
  for (local_int_t i=0; i<totalToBeSent; i++) sendBuffer[i] = xv[elementsToSend[i]];

  //
  // Send to each neighbor
  //
  std::unordered_set<void *> addr_set;
  // TODO: Thread this loop
  for (int i = 0; i < num_neighbors; i++)
  {
    local_int_t n_send = sendLength[i];
    MPI_Send(sendBuffer, n_send, MPI_DOUBLE, neighbors[i], MPI_MY_TAG, MPI_COMM_WORLD);
    if (addr_set.find(sendBuffer) == addr_set.end())
    {
      addr_set.emplace(sendBuffer);
    }
    else
    {
      printf("rank=%d 存在重复缓冲区\n");
    }

    if (pjt_flag)
    {
      if (PJTneighbors[i] != neighbors[i])
      {
        printf("存在变化的邻居 rank=%d A=%p\n", rank, (const void *)&A);
        exit(0);
      }
    }
    else
    {
      PJTneighbors.push_back(neighbors[i]);
    }
    sendBuffer += n_send;
  }
  // if (pjt_flag == false)
  //   printf("==============================================addrA=%p=num_neighbors=%d=matrix_neighbors_ct.size=%d===================================================================\n", &A, num_neighbors, matrix_neighbors_ct.size());
  //
  // Complete the reads issued above
  //
  pjt_flag=true;
  PJT_TIME_ExchangeHalo += (MPI_Wtime() - startT);

MPI_Barrier(MPI_COMM_WORLD);


  MPI_Status status;
  // TODO: Thread this loop
  for (int i = 0; i < num_neighbors; i++) {
    if (MPI_Wait(request+i, &status)) {
      std::exit(-1); // TODO: have better error exit
    }
  }

  delete [] request;

  return;
}
#endif
// ifndef HPCG_NO_MPI
