class Solution(object):
    def countStudents(self, students, sandwiches):
        count=[0,0]
        for s in students:
            count[s]+=1
        n=len(sandwiches)
        i=0
        while i<n:
            sand=sandwiches[i]

            if count[sand]==0:
                return n-i
            count[sand]=count[sand]-1
            i=i+1
        return 0
        