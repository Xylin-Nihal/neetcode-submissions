# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        n1,n2="",""
        curr1=l1
        curr2=l2
        while curr1:
            n1+=str(curr1.val)
            curr1=curr1.next
        while curr2:
            n2+=str(curr2.val)
            curr2=curr2.next
        n1=n1[::-1]
        n2=n2[::-1]
        n3=str(int(n1)+int(n2))[::-1]
        dummy=ListNode()
        curr3=dummy
        for i in n3:
            curr3.next=ListNode(int(i))
            curr3=curr3.next
        return dummy.next