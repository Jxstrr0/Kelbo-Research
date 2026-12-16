/* Exact f(n) for Erdos #788 by brute force over all B subset of J=(2n,4n).
   f(n) = min_B max_{C admissible} |B|+|C|, C subset of I=(n,2n),
   no two distinct c,c' in C with c+c' in B. */
#include <stdio.h>
#include <stdlib.h>
static int m; static unsigned adj[32];
static int best;
static void mis(unsigned cand, int size){
  if(!cand){ if(size>best) best=size; return; }
  if(size+__builtin_popcount(cand)<=best) return;
  int v=__builtin_ctz(cand);
  mis(cand & ~(1u<<v) & ~adj[v], size+1);
  mis(cand & ~(1u<<v), size);
}
int main(int argc,char**argv){
  int nmax=atoi(argv[1]);
  for(int n=2;n<=nmax;n++){
    m=n-1; int jl=2*n-1; /* J elements 2n+1..4n-1 */
    int fbest=1<<30; unsigned long long arg=0;
    for(unsigned long long B=0; B< (1ULL<<jl); B++){
      for(int i=0;i<m;i++){adj[i]=0;}
      for(int i=0;i<m;i++) for(int k=i+1;k<m;k++){
        int s=(n+1+i)+(n+1+k); /* in (2n+2, 4n-2) */
        int idx=s-(2*n+1);
        if((B>>idx)&1){adj[i]|=1u<<k;adj[k]|=1u<<i;}
      }
      best=0; mis(m?((1u<<m)-1):0,0);
      int sc=__builtin_popcountll(B)+best;
      if(sc<fbest){fbest=sc;arg=B;}
    }
    printf("n=%d f(n)=%d sqrt(n)=%.3f\n",n,fbest,__builtin_sqrt((double)n));
    fflush(stdout);
  }
}
