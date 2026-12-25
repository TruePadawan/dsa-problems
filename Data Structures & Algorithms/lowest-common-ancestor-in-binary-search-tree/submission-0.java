//Don't forget the special property of BSTs

class Solution {
    public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
        TreeNode lca = null;
        List<TreeNode> nodes = new ArrayList<>();
        nodes.add(root);
        
        int leftBound = Math.min(p.val, q.val);
        int rightBound = Math.max(p.val, q.val);
        
        while (!nodes.isEmpty()) {
            TreeNode node = nodes.removeFirst();
            
            if (node.val >= leftBound && node.val <= rightBound) {
                lca = node;
                break;
            }

            boolean searchLeft = p.val < node.val && q.val < node.val;
            boolean searchRight = p.val > node.val && q.val > node.val;
            if (node.left != null && searchLeft) nodes.add(node.left);
            else if (node.right != null && searchRight) nodes.add(node.right);
        }
        return lca;
    }
}