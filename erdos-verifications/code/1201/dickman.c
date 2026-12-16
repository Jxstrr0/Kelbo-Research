/* Share of X^beta-smooth integers in [X,2X) for beta>=3/4 (so each m<2X has at most one prime
   factor > X^beta), computed exactly as 1 - (1/X) * sum_{Y<p<2X} #{multiples of p in [X,2X)}.
   Compared with rho(1/beta) = 1 + log(beta). Segmented sieve. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
int main(int argc,char**argv){
  long LIM = atol(argv[1]);           /* sieve primes below LIM = 2*Xmax */
  double betas[]={0.75,0.9};
  long Xs[]={100000L,1000000L,10000000L,100000000L,1000000000L};
  int nx=5; while(nx>0 && 2*Xs[nx-1]>LIM) nx--;
  long nonsmooth[2][5]; memset(nonsmooth,0,sizeof nonsmooth);
  long R=(long)sqrt((double)LIM)+1;
  char *small=calloc(R+1,1); long *pr=malloc(sizeof(long)*R); int np=0;
  for(long i=2;i<=R;i++) if(!small[i]){ pr[np++]=i; for(long j=i*i;j<=R;j+=i) small[j]=1; }
  long S=1<<24; char *seg=malloc(S);
  for(long lo=2; lo<LIM; lo+=S){
    long hi=lo+S; if(hi>LIM) hi=LIM; memset(seg,0,hi-lo);
    for(int k=0;k<np;k++){ long p=pr[k]; if(p*p>=hi) break; long st=((lo+p-1)/p)*p; if(st<p*p) st=p*p;
      for(long j=st;j<hi;j+=p) seg[j-lo]=1; }
    for(long n=lo;n<hi;n++) if(!seg[n-lo]){
      for(int b=0;b<2;b++) for(int x=0;x<nx;x++){
        long X=Xs[x]; double Y=pow((double)X,betas[b]);
        if(n>Y && n<2*X) nonsmooth[b][x] += (2*X-1)/n - (X-1)/n;
      }
    }
  }
  for(int b=0;b<2;b++){ printf("beta=%.2f  rho(1/beta)=%.5f\n",betas[b],1+log(betas[b]));
    for(int x=0;x<nx;x++) printf("   X=%-11ld share smooth in [X,2X) = %.5f\n",Xs[x],1.0-(double)nonsmooth[b][x]/Xs[x]); }
  return 0;
}
