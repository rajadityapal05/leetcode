
class Solution:
    def smallestFromLeaf(self, root):
        ans = ["{"]

        def dfs(node, path):
            if not node:
                return

            path.append(chr(node.val + ord('a')))

            if not node.left and not node.right:
                s = "".join(path[::-1])
                if s < ans[0]:
                    ans[0] = s

            dfs(node.left, path)
            dfs(node.right, path)

            path.pop()

        dfs(root, [])
        return ans[0]
