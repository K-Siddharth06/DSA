class Solution(object):
    def possiblyEquals(self, s1, s2):
        n1, n2 = len(s1), len(s2)
        seen = set()

        def dfs(i, j, diff):
            if i == n1 and j == n2:
                return diff == 0
            key = (i, j, diff)
            if key in seen:
                return False
            seen.add(key)

            if i < n1 and s1[i].isdigit():
                v = 0
                k = i
                while k < n1 and s1[k].isdigit():
                    v = v * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + v):
                        return True
                return False

            if j < n2 and s2[j].isdigit():
                v = 0
                k = j
                while k < n2 and s2[k].isdigit():
                    v = v * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - v):
                        return True
                return False

            if diff > 0:
                if j < n2:
                    return dfs(i, j + 1, diff - 1)
                return False
            if diff < 0:
                if i < n1:
                    return dfs(i + 1, j, diff + 1)
                return False

            if i < n1 and j < n2 and s1[i] == s2[j]:
                return dfs(i + 1, j + 1, 0)
            return False

        return dfs(0, 0, 0)