
import java.util.HashMap;
import java.util.Map;

class validAnagram {
    public boolean isAnagram(String s, String t) {
        Map<Character,Integer> ocr = new HashMap<>();	
	for(char c : s.toCharArray()){
		ocr.merge(c, 1, Integer::sum);	
	}
	for(char c : t.toCharArray()){
		ocr.merge(c, -1, Integer::sum);	
	}
	boolean tem = true;
	for(int val: ocr.values()){
		if(val!=0) tem=false;
	};
	return tem;
    }
}
