public class Solution {
    public bool hasDuplicate(int[] nums) {
        var lookup = new Dictionary<int,int>();
        for(int i = 0; i< nums.Length; i++) {
            if (lookup.ContainsKey(nums[i])) {
                return true;
            } else {
                lookup[nums[i]] = 0;
            }
        }
        return false;
    }
}