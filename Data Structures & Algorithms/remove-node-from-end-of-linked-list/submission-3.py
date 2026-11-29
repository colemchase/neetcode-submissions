# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:            
        # reverse head
        curr = head
        prev = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp


        res = ListNode(-1, prev)

        # remove nth
        prev = res
        curr = res.next
        i = 1
        while i < n:
            if not curr.next:
                curr = h
                prev = res
            else:
                prev = curr
                curr = curr.next
            i+=1
        
        prev.next = curr.next



        # reverse one last time
        curr = res.next
        prev = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
                
        return prev

        