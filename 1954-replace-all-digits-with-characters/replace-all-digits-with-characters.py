class Solution(object):
    def replaceDigits(self, s):
        res = []
        n = len(s)
        i = 0
        while i < n:
            res.append(s[i])
            if i + 1 < n:
                res.append(chr(ord(s[i]) + int(s[i + 1])))
            i += 2
        return ''.join(res)