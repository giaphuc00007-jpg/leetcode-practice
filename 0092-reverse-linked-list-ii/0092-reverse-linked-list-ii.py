# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseBetween(self, head, left, right):
        """
        :type head: Optional[ListNode]
        :type left: int
        :type right: int
        :rtype: Optional[ListNode]
        """
        dummy = ListNode(0)
        dummy.next = head 
        prev_l = dummy 

        for _ in range(left-1):
            prev_l = prev_l.next
        curr = prev_l.next 
        for _ in range(right - left):
            temp = curr.next
            curr.next = temp.next
            temp.next = prev_l.next
            prev_l.next = temp
        return dummy.next
            