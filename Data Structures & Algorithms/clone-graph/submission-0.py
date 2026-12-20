"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        """
        print(node)
        print(node.val)
        print(node.neighbors list--)
        """
        if not node:
            return None

        node_map = dict()

        def dfs(n):

            existing_val = n.val
            existing_neighbors = n.neighbors

            if existing_val in node_map:
                curr_node_address = node_map[val]
            else:
                curr_node_address = Node(existing_val)
                node_map[existing_val]=curr_node_address

            for existing_node in existing_neighbors:
                if not existing_node.val in node_map:
                    new_node_addres = dfs(existing_node)
                else:
                    new_node_addres = node_map[existing_node.val]

                curr_node_address.neighbors.append(new_node_addres)

            return curr_node_address

        result = dfs(node)
        return result


