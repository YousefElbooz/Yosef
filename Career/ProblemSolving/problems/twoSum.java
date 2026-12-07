import java.util.HashMap;
import java.util.Map;

class twoSum {
    public int[] twoSum(int[] nums, int target) {
        //Enter an Array 
        //We want indexes of elements that add up to make the target
        //So The Naive Solution is iterating through the Array Two Times which is taking O(n^2)
        //What we can do 
        //Initillize the HashMap
        Map<Integer,Integer> result_value = new HashMap<>();
        for(int i =0;i<nums.length;i++){
            int remain = Math.abs(target - nums[i]);
            if( result_value.containsKey(remain)){
                return new int[]{ i, result_value.get(remain)};
            }
            result_value.put(nums[i],i);
            
        }
        return new int[]{};
    }
}

