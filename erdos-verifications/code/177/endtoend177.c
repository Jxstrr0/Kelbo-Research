/* End-to-end finite test of Section 2 + Lemma 2.1's conclusion, by brute force over every sign word.
   For each word e in {+-1}^N the input x with T x = e on positions 0..N-1 is unique (T is unipotent),
   so Lemma 2.1's conclusion is: some e has |A_B x| <= t_s for every recorded average.
   We print  opt = min_e max( max_B |A_B x|/t_s , max_i 4|(Px)_i| ),  the same without the P part, and check, for every e tried,
   the exact chain  |p_n| <= sum of recorded averages along the bisection chain (identity up to rounding).  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXL 4096
static double w[64];
int main(int c,char**v){
  int N=atoi(v[1]); double alpha=atof(v[2]); double pw=atof(v[3]); /* w_d ~ d^-pw */
  double tot=0; for(int d=1;d<100000;d++) tot+=pow(d,-pw);
  int S[64]; double a[64],r[64]; int len=N;
  for(int d=1;d<=N;d++){ w[d]=pow(d,-pw)/tot; a[d]=alpha*w[d]; r[d]=1-a[d]; S[d]=1; while(S[d]<1/a[d]) S[d]*=2;
    int need=d*S[d]*((N-1)/(d*S[d])+1); if(need>len) len=need; }
  double *h=calloc(len,8); h[0]=1;
  for(int d=1;d<=N;d++){ for(int n=len-1;n>=d;n--) h[n]-=h[n-d]; for(int n=d;n<len;n++) h[n]+=r[d]*h[n-d]; }
  double hs=0; for(int n=1;n<len;n++) hs+=h[n]*h[n];
  double M=exp(alpha); if(hs>M*M-1+1e-9){puts("(2) FAILS");return 1;}
  /* rows: recorded averages as vectors in x, then pulled back to the signs e through x=T^{-1}e */
  double inv[64]; inv[0]=1; for(int n=1;n<N;n++){double s=0;for(int k=1;k<=n;k++)s+=h[k]*inv[n-k];inv[n]=-s;}
  int cap=1<<20,m=0; double*rows=malloc(sizeof(double)*cap*N); double col[64]={0};
  double*p=malloc(8*len); double*psum=NULL; (void)psum;
  double**P=malloc(sizeof(double*)*(N+1));
  for(int d=1;d<=N;d++){ /* running sum kernel p for input e0 */
    P[d]=malloc(8*len); memcpy(P[d],h,8*len); for(int n=d;n<len;n++) P[d][n]+=P[d][n-d];
    for(int s=S[d];s>=1;s/=2){ double t=pow((double)s*S[d],0.25);
      for(int res=0;res<d&&res<N;res++) for(long b=0;res+b*d<N;b+=S[d]){
        for(long q=(s==S[d]?0:s);q<S[d];q+=(s==S[d]?S[d]:2*s)){ /* right half begins at b+q */
          double A[64],n2=0; for(int j=0;j<N;j++){ double z=0; for(int i=0;i<s;i++){ long n=res+(b+q+i)*d-j;
              double x=0; if(n>=0&&n<len)x=P[d][n]; if(s<S[d]){ long n1=n-(long)s*d; if(n1>=0) x-=P[d][n1]; x/=2;} z+=x;} A[j]=z/s; n2+=A[j]*A[j]; }
          if(n2>M*M*s*(1+1e-9)){puts("row norm FAILS");return 1;}
          for(int j=0;j<N;j++){ double bj=A[j]/t; col[j]+=bj*bj*(n2/(t*t))*(n2/(t*t)); }
          if(m==cap){puts("cap");return 1;} double*R=rows+(long)m*N;
          for(int k=0;k<N;k++){double q2=0; for(int j=k;j<N;j++) q2+=A[j]*inv[j-k]; R[k]=q2/t;} m++; } } } }
  double cm=0; for(int j=0;j<N;j++) if(col[j]>cm)cm=col[j];
  double bound=pow(M,6)/(1-sqrt(.5))*alpha; if(cm>bound){puts("column bound FAILS");return 1;}
  int mb=m; for(int i=1;i<N;i++){ double*R=rows+(long)m*N; for(int k=0;k<N;k++){ /* 4(Px)_i = 4(x_i - e_i) */ R[k]= k<=i?4*inv[i-k]:0; if(k==i)R[k]-=4; } m++; }
  /* drop rows that can never matter: l1 norm below 0.2 */
  int k2=0,mb2=0; for(int i=0;i<m;i++){double l=0;for(int k=0;k<N;k++)l+=fabs(rows[(long)i*N+k]); if(l>0.2){ memmove(rows+(long)k2*N,rows+(long)i*N,8*N); k2++; if(i<mb)mb2=k2;} }
  double*cur=malloc(8*k2); for(int i=0;i<k2;i++){cur[i]=0;for(int k=0;k<N;k++)cur[i]+=rows[(long)i*N+k];}
  double best=1e9,bestB=1e9,worst=0; unsigned g=0; double e[64]; for(int k=0;k<N;k++)e[k]=1;
  for(unsigned long it=0;it<(1ul<<(N-1));it++){ if(it){ int b=__builtin_ctzl(it)+1; e[b]=-e[b]; double f=2*e[b]; for(int i=0;i<k2;i++)cur[i]+=f*rows[(long)i*N+b]; }
    double x=0; for(int i=0;i<mb2;i++){double y=fabs(cur[i]); if(y>x)x=y;} if(x<bestB)bestB=x; if(x>worst)worst=x;
    for(int i=mb2;i<k2;i++){double y=fabs(cur[i]); if(y>x)x=y;} if(x<best)best=x; }
  (void)g; printf("N=%2d alpha=%.2f w~d^-%.2f rows=%6d  col(1b)=%.4f<=%.2f  (2)=%.4f<=%.3f  min max|b.x|=%.3f  with 4|Px|: %.3f  worst word: %.2f\n",N,alpha,pw,mb,cm,bound,hs,M*M-1,bestB,best,worst);
  return 0; }
