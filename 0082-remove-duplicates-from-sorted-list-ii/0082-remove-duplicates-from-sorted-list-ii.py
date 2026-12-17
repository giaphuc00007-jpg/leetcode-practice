# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        dummy = ListNode(0)
        dummy.next = head 
        curr = dummy
        check = curr.next 
        while check:
            while check.next and check.val == check.next.val:
                check = check.next 
            if curr.next == check:
                curr = check
            elif curr.next != check:
                curr.next = check.next
            check = check.next
        return dummy.next
            