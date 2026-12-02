import itertools, sys
from poly import *
n=3; R=int(sys.argv[1])
cnt=0; viol=0
best=None
# subsets bitmask 1..7
for f1,f2,f4 in itertools.product(range(R+1),repeat=3):
  for f3 in range(max(f1,f2), min(f1+f2,R)+1):
    for f5 in range(max(f1,f4), min(f1+f4,R)+1):
      for f6 in range(max(f2,f4), min(f2+f4,R)+1):
        for f7 in range(max(f3,f5,f6), R+1):
          f=[0,f1,f2,f3,f4,f5,f6,f7]
          if not is_polymatroid(f,n): continue
          cnt+=1
          c=support_enum(f,n)
          v=ulc_violation(c,n)
          # slack ratio for k=2
          if v: viol+=1; print("VIOL",f,c,v)
print("checked",cnt,"violations",viol)
