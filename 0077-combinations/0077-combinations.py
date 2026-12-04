class Solution(object):
    def combine(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: List[List[int]]
        """

        result = []
        save = [i for i in range(1,n+1)]
        def backtracking(index,attend):
            if len(attend) == k:
                result.append(attend[:])
                return 

            if index >= n:
                return 

            attend.append(save[index])
            backtracking(index+1,attend)
            
            attend.pop()
            
            backtracking(index+1,attend)
        
        backtracking(0,[])
        return result

