class Solution(object):
    def calculate(self, s):
        total=0
        last=0
        num=0
        op='+'
        n=len(s)
        for i in range(n):
            ch=s[i]
            if '0' <=ch <= '9':
                num = num * 10 + ord(ch) - 48
            if (ch != ' ' and not ('0' <= ch <= '9')) or i == n - 1:
                if op == '+':
                    total += last
                    last = num
                elif op == '-':
                    total += last
                    last = -num
                elif op == '*':
                    last *= num
                else:
                    if last < 0:
                        last = -(-last // num)
                    else:
                        last = last // num
                op = ch
                num = 0
        return total + last
        