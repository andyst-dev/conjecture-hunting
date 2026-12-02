/* Two-cop game solver: decides whether c(G) <= 2, by retrograde analysis of the game with two cops.
   Graphs with domination number <= 2 or that are cop-win are accepted immediately (cops start on a
   dominating pair; one cop suffices), everything else gets the full game analysis.
   Reads graph6 (n <= 16) on stdin. Prints totals; with -v prints one line per graph:
   0 = cop number >= 3, 1 = cop number <= 2. With -l prints the graph6 of every graph with c(G) >= 3. With -g skips the shortcuts (full game for every graph).
   Part of cases/copwin-count-a220840 (AI-assisted, unrefereed). */
#include <stdio.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static int n; static uint32_t N[16];
static int copwin1(void){ /* dismantlability */
  uint32_t alive=(1u<<n)-1; int left=n, ch=1;
  while(left>1&&ch){ch=0;
    for(int v=0;v<n&&!ch;v++) if(alive>>v&1){uint32_t Nv=N[v]&alive;
      for(int u=0;u<n;u++) if(u!=v&&(alive>>u&1)&&(Nv>>u&1)&&(Nv&~(N[u]&alive))==0){alive&=~(1u<<v);left--;ch=1;break;}}}
  return left==1;
}
static int dom2(void){ uint32_t all=(1u<<n)-1;
  for(int a=0;a<n;a++) for(int b=a;b<n;b++) if((N[a]|N[b])==all) return 1; return 0; }
static int cop2game(void){
  /* state index p = c1*n+c2 (ordered pair); W[r] = 128-bit set of pairs p: cops at p, robber at r, robber to move, cops win */
  u128 W[16], M[256];
  for(int c1=0;c1<n;c1++) for(int c2=0;c2<n;c2++){ u128 m=0;
    for(int d1=0;d1<n;d1++) if(N[c1]>>d1&1) for(int d2=0;d2<n;d2++) if(N[c2]>>d2&1) m|=((u128)1)<<(d1*n+d2);
    M[c1*n+c2]=m; }
  for(int r=0;r<n;r++){ W[r]=0; for(int c=0;c<n;c++){ W[r]|=((u128)1)<<(r*n+c); W[r]|=((u128)1)<<(c*n+r);} }
  int ch=1;
  while(ch){ ch=0;
    for(int r=0;r<n;r++) for(int p=0;p<n*n;p++){
      if((W[r]>>p)&1) continue;
      int c1=p/n, c2=p%n, ok=1;
      for(int r2=0;r2<n&&ok;r2++) if(N[r]>>r2&1){
        if(r2==c1||r2==c2) continue;
        if((M[p]&W[r2])==0) ok=0; }
      if(ok){ W[r]|=((u128)1)<<p; ch=1; } } }
  for(int p=0;p<n*n;p++){ int all=1;
    for(int r=0;r<n&&all;r++) if((M[p]&W[r])==0) all=0;
    if(all) return 1; }
  return 0;
}
int main(int argc,char**argv){
  int verbose=(argc>1&&!strcmp(argv[1],"-v")), list=(argc>1&&!strcmp(argv[1],"-l")), nofilter=(argc>1&&!strcmp(argv[1],"-g"));
  char line[256]; long long tot=0, le2=0, full=0;
  while(fgets(line,sizeof line,stdin)){
    n=line[0]-63; memset(N,0,sizeof N);
    int p=1,bit=5,val=line[p]-63;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit<0){p++;val=line[p]-63;bit=5;}
      if((val>>bit)&1){N[i]|=1u<<j;N[j]|=1u<<i;} bit--; }
    for(int i=0;i<n;i++) N[i]|=1u<<i;
    tot++;
    int res;
    if(!nofilter&&(dom2()||copwin1())) res=1; else { full++; res=cop2game(); }
    le2+=res;
    if(verbose) printf("%d\n",res);
    if(list&&!res) fputs(line,stdout);
  }
  if(!verbose&&!list) printf("total %lld copnumber<=2 %lld fullgame %lld\n",tot,le2,full);
}
