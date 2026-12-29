class Solution(object):
    def predictPartyVictory(self, senate):
        n=len(senate)
        R=[]
        D=[]
        i=0
        while i<n:
            if senate[i]=='R':
                R.append(i)
            else:
                D.append(i)
            i=i+1
        rh=0
        dh=0
        while rh<len(R) and dh<len(D):
            r=R[rh]
            d=D[dh]
            rh+=1
            dh+=1
            if r<d:
                R.append(r+n)
            else:
                D.append(d+n)
        if rh<len(R):
            return "Radiant"
        return "Dire"
        