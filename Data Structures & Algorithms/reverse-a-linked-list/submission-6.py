# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur = head
        stack = []
        node = None

        while cur:
            node = ListNode(cur.val)
            node.next = stack[-1] if stack else None
            stack.append(node)
            cur = cur.next

        return node

        