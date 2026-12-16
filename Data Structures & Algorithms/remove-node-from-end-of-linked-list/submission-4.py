# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        curr = head
        if not head:
            return

        if not head.next:
            head = None
            return

        while curr:
            count+=1
            curr = curr.next
        
        if count == n:
            return head.next

        delete_index = count-n-1
        index = 0
        curr = head

        while index<delete_index:
            index+=1
            curr = curr.next

        curr.next = curr.next.next

        return head
