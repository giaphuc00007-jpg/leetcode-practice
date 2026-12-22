class Solution(object):
    def numDecodings(self, s):
        """
        :type s: str
        :rtype: int
        """
        if len(s) == 1:
            if s == '0':
                return 0
            return 1 

        dp = [0] * (len(s)+1) 
        dp[0] = 1 
        dp[1] = 0 if s[0] == '0' else 1
        for i in range(2,len(s) + 1):
            if int(s[i-1]) != 0:
                dp[i] += dp[i-1]
            if int(s[i-2:i]) < 27 and int(s[i-2:i]) > 9:
                dp[i] += dp[i-2]
        return dp[-1]
