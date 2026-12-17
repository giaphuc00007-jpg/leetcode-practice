# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def partition(self, head, x):
        """
        :type head: Optional[ListNode]
        :type x: int
        :rtype: Optional[ListNode]
        """
        
        dummy= ListNode(0)
        small = dummy 

        start = ListNode(0)
        big = start

        curr = head 
        while curr:
            if curr.val < x:
                small.next = curr
                small = small.next 
            if curr.val >= x:
                big.next = curr
                big = big.next
            curr = curr.next

        big.next = None
        small.next = start.next
        return dummy.next