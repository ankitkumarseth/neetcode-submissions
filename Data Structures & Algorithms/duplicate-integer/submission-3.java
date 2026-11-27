
class Solution {
    public boolean hasDuplicate(int[] nums) {
        //return Arrays.stream(nums).distinct().count() != nums.length;
        Set<Integer> numsSet = new HashSet<Integer>();
        for (int num : nums){
            if(!numsSet.add(num)){
                return true;
            }
        }
        return false;
    }
}