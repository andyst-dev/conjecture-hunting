/* cop-win test by greedy dismantling (repeatedly delete a vertex v with N[v] contained in N[u], u != v; cop-win iff one vertex remains).
   Reads graph6 lines (n <= 31) on stdin; prints totals, or one 0/1 per graph with -v.
   Part of cases/copwin-count-a220840 (AI-assisted, unrefereed). */
#include <stdio.h>
#include <string.h>
#include <stdint.h>
/* reads graph6 lines, counts dismantlable (cop-win) graphs */
int main(int argc, char **argv){
  int verbose = (argc > 1 && argv[1][0]=='-' && argv[1][1]=='v');
  char line[256]; long long tot=0, cw=0;
  while(fgets(line,sizeof line,stdin)){
    int n=line[0]-63; uint32_t adj[32]; memset(adj,0,sizeof adj);
    int k=0, p=1; int bit=5; int val=line[p]-63;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){
      if(bit<0){p++; val=line[p]-63; bit=5;}
      if((val>>bit)&1){adj[i]|=1u<<j; adj[j]|=1u<<i;}
      bit--;
    }
    tot++;
    uint32_t alive=(n==32)?0xffffffffu:((1u<<n)-1);
    int left=n, changed=1;
    while(left>1 && changed){
      changed=0;
      for(int v=0;v<n && !changed;v++) if(alive>>v&1){
        uint32_t Nv=(adj[v]&alive)|(1u<<v);
        for(int u=0;u<n;u++) if(u!=v && (alive>>u&1) && (Nv>>u&1)){
          uint32_t Nu=(adj[u]&alive)|(1u<<u);
          if((Nv & ~Nu)==0){alive&=~(1u<<v); left--; changed=1; break;}
        }
      }
    }
    if(left==1) cw++;
    if(verbose) printf("%d\n", left==1);
  }
  if(!verbose) printf("total %lld copwin %lld\n",tot,cw);
}
