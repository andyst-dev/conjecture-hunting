/* Exhaustive float screen of Cazenave Conj. 2 (lambda2(A) <= mu1(L) - 2) over geng output.
   Prefilter (exact reasoning, float inertia): mu1 >= Delta + 1, so if A has at most one eigenvalue
   > Delta - 1 the graph satisfies Conj. 2. The count of eigenvalues > s = Delta - 1 + 1e-7 is the
   number of positive pivots of LDL^T(A - sI) (Sylvester). If a pivot is tiny, fall back to the full path.
   Survivors: cyclic Jacobi eigenvalues of A and L, slack = mu1 - 2 - lambda2.
   With "-audit" as second argument every graph gets the full computation (used by test_screen11.py).
   Prints a summary; writes graph6 + slack of every graph with slack < THRESH to stdout lines "H ...".
   Part of cases/cazenave-spectral (AI-assisted, unrefereed). */
#include <stdio.h>
#include <string.h>
#include <math.h>
#include <stdlib.h>
#define MX 16
static void jacobi(int n, double a[MX][MX], double *ev){
  for(int sweep=0;sweep<100;sweep++){
    double off=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) off+=a[i][j]*a[i][j];
    if(off<1e-22) break;
    for(int p=0;p<n;p++) for(int q=p+1;q<n;q++){
      if(fabs(a[p][q])<1e-300) continue;
      double th=(a[q][q]-a[p][p])/(2*a[p][q]);
      double t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)), c=1/sqrt(t*t+1), s=t*c;
      for(int k=0;k<n;k++){ double akp=a[k][p], akq=a[k][q]; a[k][p]=c*akp-s*akq; a[k][q]=s*akp+c*akq; }
      for(int k=0;k<n;k++){ double apk=a[p][k], aqk=a[q][k]; a[p][k]=c*apk-s*aqk; a[q][k]=s*apk+c*aqk; }
    } }
  for(int i=0;i<n;i++) ev[i]=a[i][i];
}
static int cmpd(const void*x,const void*y){ double a=*(double*)x,b=*(double*)y; return (a<b)-(a>b); } /* descending */
int main(int argc,char**argv){
  double THRESH = argc>1 ? atof(argv[1]) : 0.05;
  int audit = (argc>2 && !strcmp(argv[2],"-audit")); /* full computation on every graph; print 'A <filtered> <slack>' */
  char line[256]; long long tot=0, surv=0, viol=0, fallback=0; double minslack=1e9; char minline[256]="";
  while(fgets(line,sizeof line,stdin)){
    int n=line[0]-63; int A[MX][MX]; memset(A,0,sizeof A);
    int p=1,bit=5,val=line[p]-63;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit<0){p++;val=line[p]-63;bit=5;}
      if((val>>bit)&1){A[i][j]=A[j][i]=1;} bit--; }
    tot++;
    int deg[MX], D=0; for(int i=0;i<n;i++){ deg[i]=0; for(int j=0;j<n;j++) deg[i]+=A[i][j]; if(deg[i]>D) D=deg[i]; }
    /* inertia of A - sI */
    double M[MX][MX]; double s=D-1+1e-7; int pos=0, bad=0;
    for(int i=0;i<n;i++) for(int j=0;j<n;j++) M[i][j]=A[i][j]-(i==j?s:0);
    for(int k=0;k<n;k++){ double piv=M[k][k];
      if(fabs(piv)<1e-9){ bad=1; break; }
      if(piv>0) pos++;
      for(int i=k+1;i<n;i++){ double f=M[i][k]/piv; if(f!=0) for(int j=k+1;j<n;j++) M[i][j]-=f*M[k][j]; } }
    if(bad) fallback++;
    int filtered = (!bad && pos<=1);
    if(filtered && !audit) continue;
    surv++;
    double a[MX][MX], l[MX][MX], la[MX], mu[MX];
    for(int i=0;i<n;i++) for(int j=0;j<n;j++){ a[i][j]=A[i][j]; l[i][j]=(i==j?deg[i]:-A[i][j]); }
    jacobi(n,a,la); jacobi(n,l,mu);
    qsort(la,n,sizeof(double),cmpd); qsort(mu,n,sizeof(double),cmpd);
    double slack=mu[0]-2-la[1];
    if(audit){ printf("A %d %.12f\n",filtered,slack); if(filtered) continue; }
    if(slack<minslack){ minslack=slack; strcpy(minline,line); }
    if(slack<0) viol++;
    if(slack<THRESH){ line[strcspn(line,"\n")]=0; printf("H %s %.10f\n",line,slack); }
  }
  minline[strcspn(minline,"\n")]=0;
  printf("S total %lld survivors %lld fallback %lld violations %lld minslack %.10f at %s\n",tot,surv,fallback,viol,minslack,minline);
}
