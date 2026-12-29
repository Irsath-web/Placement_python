height=[4,2,0,3,2,5]
left,right=0,len(height)-1
lm,rm,rw=0,0,0
while left<right:
    lm,rm=max(lm,height[left]),max(rm,height[right])
    rw+=(lm-height[left]) if lm<rm else (rm-height[right])
    left,right=(left+1,right) if lm<rm else (left,right-1)
print(rw)