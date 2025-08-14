class Solution(object):
    def firstUniqChar(self, a):        
        c=Counter(a)
        for i,n in enumerate(a):
           if c[n]==1:
              return i
        return -1
