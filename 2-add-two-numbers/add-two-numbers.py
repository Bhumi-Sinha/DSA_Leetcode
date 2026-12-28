# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, a, b):
        sent = ptr = ListNode()
        rem = 0
        while a or b or rem:
            rem, digit = divmod(rem + (a.val if a else 0) + (b.val if b else 0), 10)
            ptr.next = ListNode(digit)
            ptr, a, b = ptr.next, a and a.next, b and b.next
        return sent.next
