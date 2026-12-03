/* Float screen: HT(G) = m*Kf + A, A = 1/2 sum_{u<v} |Rd(u)-Rd(v)|, Rd(u)=sum_x d(x) R(u,x). Keeps top-K for A and HT. */
#include <stdio.h>
#include <string.h>
#include <math.h>
#include <stdlib.h>
#define MX 16
#define K 8
typedef struct { double v; char g[64]; } E;
static E top[2][K]; static int nt[2]={0,0};
static void push(int w,double v,const char*g){
  /* keep K largest distinct-ish entries (allow ties) */
  if(nt[w]==K && v<=top[w][K-1].v) return;
  int i = nt[w]<K ? nt[w]++ : K-1;
  while(i>0 && top[w][i-1].v<v){ top[w][i]=top[w][i-1]; i--; }
  top[w][i].v=v; strncpy(top[w][i].g,g,63); top[w][i].g[63]=0;
}
static int cmp(const void*a,const void*b){ double x=*(double*)a,y=*(double*)b; return (x>y)-(x<y); }
int main(){
  char line[256]; long long tot=0;
  while(fgets(line,sizeof line,stdin)){
    line[strcspn(line,"\n")]=0;
    int n=line[0]-63; int A[MX][MX]; memset(A,0,sizeof A);
    int p=1,bit=5,val=line[p]-63;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit<0){p++;val=line[p]-63;bit=5;}
      if((val>>bit)&1){A[i][j]=A[j][i]=1;} bit--; }
    tot++;
    double M[MX][2*MX]; int deg[MX], m=0;
    for(int i=0;i<n;i++){deg[i]=0; for(int j=0;j<n;j++) deg[i]+=A[i][j]; m+=deg[i];}
    m/=2;
    for(int i=0;i<n;i++) for(int j=0;j<n;j++){ M[i][j]=(i==j?deg[i]:-A[i][j])+1.0/n; M[i][n+j]=(i==j); }
    for(int k=0;k<n;k++){ int piv=k; for(int i=k+1;i<n;i++) if(fabs(M[i][k])>fabs(M[piv][k])) piv=i;
      if(piv!=k) for(int j=0;j<2*n;j++){double t=M[k][j];M[k][j]=M[piv][j];M[piv][j]=t;}
      double d=M[k][k]; for(int j=0;j<2*n;j++) M[k][j]/=d;
      for(int i=0;i<n;i++) if(i!=k){ double f=M[i][k]; if(f!=0) for(int j=0;j<2*n;j++) M[i][j]-=f*M[k][j]; } }
    double R[MX][MX], Rd[MX], Kf=0;
    for(int i=0;i<n;i++) for(int j=0;j<n;j++) R[i][j]=M[i][n+i]+M[j][n+j]-2*M[i][n+j];
    for(int i=0;i<n;i++){ Rd[i]=0; for(int x=0;x<n;x++) Rd[i]+=deg[x]*R[i][x]; for(int j=i+1;j<n;j++) Kf+=R[i][j]; }
    qsort(Rd,n,sizeof(double),cmp);
    double As=0; for(int i=0;i<n;i++) As+=(2*i-n+1)*Rd[i]; As*=0.5;
    push(0,As,line); push(1,m*Kf+As,line);
  }
  printf("total %lld\n",tot);
  for(int w=0;w<2;w++) for(int i=0;i<nt[w];i++) printf("%s %.9f %s\n", w?"HT":"A", top[w][i].v, top[w][i].g);
  return 0;
}
