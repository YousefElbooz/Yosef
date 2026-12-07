

import java.util.HashMap;
import java.util.Map;
class containsDuplicates {
    public boolean containsDuplicate(int[] nums) {
        Map<Integer,Integer> ocr = new HashMap<>();
        for (int i : nums) {
            if(ocr.containsKey(i)){
                return true;
            }
            else{
                ocr.put(i,1);
            }
        }
        return false;
    }
}
