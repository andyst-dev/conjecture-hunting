#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stdlib.h>
/* Plausible faulty dismantling rules, used to test whether a simple implementation bug explains
   Baird et al.'s f1(10) = 2,258,313. Usage: ./geng -cq N | ./bug_models MODE. Result: no mode
   reproduces OEIS for n <= 9 except the correct ones (0, 6). Part of cases/copwin-count-a220840.
   mode:
 0 correct: N[v] ⊆ N[u], u adjacent
 1 open:    N(v) ⊆ N(u), any u != v
 2 closed-any: N(v) ⊆ N[u] , any u != v (u need not be adjacent)
 3 N(v)\{u} ⊆ N(u) any u (no adjacency requirement)
 4 single sweep: one pass over v=0..n-1 in order, no restart
 5 correct rule but candidate dominators u restricted to u > v (index order)
 6 correct rule, but stop when 2 vertices remain and accept */
int mode;
int main(int argc,char**argv){ mode=atoi(argv[1]); int pr=argc>2;
  char line[256]; long long cw=0;
  while(fgets(line,sizeof line,stdin)){
    int n=line[0]-63; uint32_t A[32]; memset(A,0,sizeof A);
    int p=1,bit=5,val=line[p]-63;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit<0){p++;val=line[p]-63;bit=5;}
      if((val>>bit)&1){A[i]|=1u<<j;A[j]|=1u<<i;} bit--; }
    uint32_t alive=(n==32)?~0u:((1u<<n)-1); int left=n, ch=1, passes=0;
    while(left>1&&ch){ ch=0; passes++;
      for(int v=0;v<n;v++){ if(!(alive>>v&1)) continue; if(left<=1) break;
        uint32_t Nv=A[v]&alive;
        for(int u=0;u<n;u++){ if(u==v||!(alive>>u&1)) continue;
          uint32_t Nu=A[u]&alive; int dom=0;
          switch(mode){
            case 0: case 4: case 6: dom=(Nv>>u&1)&&((Nv&~(1u<<u)&~Nu)==0); break;
            case 5: dom=(u>v)&&(Nv>>u&1)&&((Nv&~(1u<<u)&~Nu)==0); break;
            case 1: dom=((Nv&~Nu)==0); break;
            case 2: dom=((Nv&~(Nu|(1u<<u)))==0); break;
            case 3: dom=(((Nv&~(1u<<u))&~Nu)==0); break; }
          if(dom){ alive&=~(1u<<v); left--; ch=1; break; } }
        if(ch && mode!=4) break; }
      if(mode==4) break;
      if(mode==6 && left==2) { left=1; break; } }
    int win=(left==1);
    if(win) cw++;
    if(pr && win!= (pr?0:0)) {}
  }
  printf("mode %d copwin %lld\n",mode,cw);
}
