class MyStack(object):

    def __init__(self):
        self.q=[]
        self.head=0
        

    def push(self, x):
        q=self.q
        q.append(x)
        for i in range(len(q)-self.head-1):
            q.append(q[self.head])
            self.head+=1
        """
        :type x: int
        :rtype: None
        """
        

    def pop(self):
        """
        :rtype: int
        """
        x=self.q[self.head]
        self.head+=1
        return x
        

    def top(self):
        """
        :rtype: int
        """
        return self.q[self.head]
        

    def empty(self):
        """
        :rtype: bool
        """
        return self.head==len(self.q)
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()