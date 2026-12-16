/* Numerical sanity checks for the Erdos #1201 note.
   Computes P+(m) for m <= N+H, then
   (a) the share of X^beta-smooth m in [X,2X) vs rho(1/beta)=1+log(beta) (valid for 1/2<=beta<1);
   (b) the share of bad n <= N (all of n..n+h-1 are n^(1-eps)-smooth) for h=1..H. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int argc,char**argv){
  long N = argc>1? atol(argv[1]) : 10000000L; int H=16;
  long M = N+H+1;
  unsigned *P = malloc(sizeof(unsigned)*(M+1));
  for(long i=0;i<=M;i++) P[i]=1;
  for(long p=2;p<=M;p++) if(P[p]==1) for(long q=p;q<=M;q+=p) P[q]=p; /* increasing p => largest prime factor */
  double epss[]={0.5,0.3,0.2,0.1};
  for(int e=0;e<4;e++){
    double eps=epss[e], beta=1-eps/2, r=1+log(beta);
    long X=N/2; double Y=pow((double)X,beta); long s=0;
    for(long m=X;m<2*X;m++) if(P[m]<=Y) s++;
    printf("eps=%.2f beta=%.3f  rho(1/beta)=%.4f  share of X^beta-smooth in [X,2X), X=%ld: %.4f\n",eps,beta,r,X,(double)s/X);
    long bad[17]={0};
    for(long n=2;n<=N;n++){
      double T=pow((double)n,1-eps); int run=0;
      for(int j=0;j<H;j++){ if(P[n+j]<=T) run++; else break; }
      for(int h=1;h<=run;h++) bad[h]++;
    }
    double r0=1+log(1-eps);
    printf("  bad share (all n..n+h-1 are n^(1-eps)-smooth), n<=%ld; independent model rho(1/(1-eps))^h with rho=%.4f\n",N,r0);
    for(int h=1;h<=H;h++) printf("   h=%2d  %.6f  model %.6f\n",h,(double)bad[h]/(N-1),pow(r0,h));
  }
  return 0;
}
