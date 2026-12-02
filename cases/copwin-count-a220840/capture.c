/* Capture time of cop-win graphs (one cop), by retrograde analysis with levels.
   capt(G) = min over cop starts c of max over robber starts r of the number of cop moves needed.
   Reads graph6 (n <= 31). Non-cop-win graphs are skipped. Prints the histogram of capture times;
   with -m K prints the graph6 of every cop-win graph with capture time >= K.
   Part of cases/copwin-count-a220840 (AI-assisted, unrefereed). */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <stdint.h>
#define INF 1000
int main(int argc,char**argv){
  int mk = (argc>2&&!strcmp(argv[1],"-m")) ? atoi(argv[2]) : INF;
  char line[256]; long long hist[64]={0}, cw=0;
  static int T[32][32]; /* T[c][r]: cop at c, robber at r, robber to move: cop moves still needed */
  while(fgets(line,sizeof line,stdin)){
    int n=line[0]-63; uint32_t N[32]; memset(N,0,sizeof N);
    int p=1,bit=5,val=line[p]-63;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit<0){p++;val=line[p]-63;bit=5;}
      if((val>>bit)&1){N[i]|=1u<<j;N[j]|=1u<<i;} bit--; }
    for(int i=0;i<n;i++) N[i]|=1u<<i;
    for(int c=0;c<n;c++) for(int r=0;r<n;r++) T[c][r]=(c==r)?0:INF;
    for(int k=1;k<=2*n+2;k++){ int ch=0;
      for(int c=0;c<n;c++) for(int r=0;r<n;r++){ if(T[c][r]<INF) continue;
        int ok=1;
        for(int r2=0;r2<n&&ok;r2++) if(N[r]>>r2&1){ if(r2==c) continue;
          int best=INF; for(int c2=0;c2<n;c2++) if((N[c]>>c2&1)&&T[c2][r2]<best) best=T[c2][r2];
          if(best>k-1) ok=0; }
        if(ok){ T[c][r]=k; ch=1; } }
      if(!ch) break; }
    int capt=INF;
    for(int c=0;c<n;c++){ int worst=0;
      for(int r=0;r<n;r++){ if(r==c) continue;
        int best=INF; for(int c2=0;c2<n;c2++) if((N[c]>>c2&1)&&T[c2][r]<best) best=T[c2][r];
        int v=(best>=INF)?INF:best+1; if(v>worst) worst=v; }
      if(worst<capt) capt=worst; }
    if(n==1) capt=0;
    if(capt>=INF) continue;
    cw++; hist[capt]++;
    if(capt>=mk) fputs(line,stdout);
  }
  if(mk==INF){ printf("copwin %lld; capture-time histogram:",cw);
    for(int i=0;i<64;i++) if(hist[i]) printf(" %d:%lld",i,hist[i]); printf("\n"); }
}
