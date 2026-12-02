/* independent cop-win test: retrograde analysis of the cops-and-robber game (no dismantling).
   Reads graph6 lines (n <= 31) on stdin; prints totals, or one 0/1 per graph with -v.
   Part of cases/copwin-count-a220840 (AI-assisted, unrefereed). */
#include <stdio.h>
#include <string.h>
#include <stdint.h>
/* independent cop-win test: retrograde game analysis (no dismantling) */
int main(int argc, char **argv){
  int verbose = (argc > 1 && argv[1][0]=='-' && argv[1][1]=='v');
  char line[256]; long long tot=0, cw=0;
  while(fgets(line,sizeof line,stdin)){
    int n=line[0]-63; uint32_t N[32]; memset(N,0,sizeof N);
    int p=1, bit=5, val=line[p]-63;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){
      if(bit<0){p++; val=line[p]-63; bit=5;}
      if((val>>bit)&1){N[i]|=1u<<j; N[j]|=1u<<i;}
      bit--;
    }
    for(int i=0;i<n;i++) N[i]|=1u<<i; /* closed nbhds */
    tot++;
    /* W[r] = set of cop positions c such that (cop at c, robber at r, robber to move) is cop-won */
    uint32_t W[32];
    for(int r=0;r<n;r++) W[r]=1u<<r;
    int changed=1;
    while(changed){
      changed=0;
      for(int r=0;r<n;r++) for(int c=0;c<n;c++){
        if(W[r]>>c&1) continue;
        int ok=1;
        for(int r2=0;r2<n && ok;r2++) if(N[r]>>r2&1){
          if(r2==c) continue; /* moving onto the cop loses */
          if((N[c]&W[r2])==0) ok=0;
        }
        if(ok){W[r]|=1u<<c; changed=1;}
      }
    }
    int win=0;
    for(int c=0;c<n && !win;c++){
      int all=1;
      for(int r=0;r<n && all;r++) if((N[c]&W[r])==0) all=0;
      if(all) win=1;
    }
    cw+=win;
    if(verbose) printf("%d\n", win);
  }
  if(!verbose) printf("total %lld copwin %lld\n",tot,cw);
}
