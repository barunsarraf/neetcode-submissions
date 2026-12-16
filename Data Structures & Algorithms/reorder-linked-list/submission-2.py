# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:

    def reverse(self,curr):
        tmp = curr
        prev = None

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        return prev


    def reorderList(self, head: Optional[ListNode]) -> None:
        count = 0
        current = head

        if not head or not head.next:
            return None

        while current!=None:
            count+=1
            current = current.next

        print("count calculated", count)

        fast = head
        slow = fast
        before_slow = slow

        mid = 0
        if count%2==0:
            mid = count//2
        else:
            mid = count//2+1

        val = 0
        print("mid", mid)

        while val<mid:
            before_slow = slow
            slow = fast
            fast= fast.next
            val+=1

        """
        1,2,5,4,3 =>  3  => 1,2,5,4,3 =>1,5,2,4,3 
                                c   m      
        
        1,2,3,4 => 2 => 1,2,4,3  =>1,4,2,3
        
            m
        """
        if not count%2==0:
            mid_node = slow
            next_node = self.reverse(mid_node)
            before_slow.next = None
        else:
            mid_node = fast
            next_node = self.reverse(mid_node)
            slow.next = None

        p = head
        q = next_node
        print(p.val)
        print(q.val)


        while p and q:
            temp1 = p.next
            temp2 = q.next

            p.next = q

            if temp1:
                q.next = temp1

            p= temp1
            q = temp2



        




