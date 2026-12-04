# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        if head is None:
            return None
        tail = head
        cnt = 1
        l = [head.val]
        while tail.next:
            cnt+=1
            tail = tail.next
            l.append(tail.val)
        l = sorted(l)
        dumb = ListNode(0)
        dum = dumb
        for i in l:
            dum.next = ListNode(i)
            dum = dum.next
        return dumb.next