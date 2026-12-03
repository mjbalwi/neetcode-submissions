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
            print("cur", cur.val)
            node = ListNode(cur.val)
            print("node: ", node.val)
            node.next = stack[-1] if stack else None
            cur = cur.next
            stack.append(node)
    

        return node


        