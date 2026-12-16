/* Brute-force g(k) = least n > k+1 with p !| C(n,k) for all primes p <= k,
   using Lucas digit dominance (independently cross-checked with Kummer in lemma31.py).
   Compares with L_k = lcm(1..k). Usage: gk KMAX NMAX */
#include <stdio.h>
#include <stdlib.h>
static int isprime(int n){if(n<2)return 0;for(int d=2;d*d<=n;d++)if(n%d==0)return 0;return 1;}
int main(int argc,char**argv){
  int KMAX=atoi(argv[1]); long long NMAX=atoll(argv[2]);
  for(int k=2;k<=KMAX;k++){
    int ps[64],np=0; for(int p=2;p<=k;p++) if(isprime(p)) ps[np++]=p;
    /* L_k as long double / exact if fits */
    unsigned __int128 L=1; for(int i=1;i<=k;i++){unsigned __int128 a=L,b=i; while(b){unsigned __int128 t=a%b;a=b;b=t;} L=L/a*i;}
    long long g=-1;
    for(long long n=k+2;n<=NMAX;n++){
      int ok=1;
      for(int i=0;i<np&&ok;i++){long long p=ps[i],a=n,b=k; while(b){ if(b%p>a%p){ok=0;break;} a/=p;b/=p;}}
      if(ok){g=n;break;}
    }
    double Ld=(double)L;
    if(g<0) printf("k=%2d g>%lld  L_k=%.6g\n",k,NMAX,Ld);
    else printf("k=%2d g=%lld  L_k=%.6g  g<L_k:%s\n",k,g,Ld,((unsigned __int128)g<L)?"yes":"NO");
    fflush(stdout);
  }
}
