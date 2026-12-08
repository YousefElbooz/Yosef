
import java.util.HashMap;
import java.util.List;
import java.util.Map;

class groupAnagrams {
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

    public List<List<String>> groupAnagrams(String[] strs) {
	//map the strings by its cumalitive length first
	Map<Integer,List<String>> groups = new HashMap<>();
	for(String str: strs){
		int size =0;
		for(char x : str.toCharArray()){
			size+=x;
		}
		if(groups.containsKey(size)) groups.get(size).add(str);
		else groups.put(size,List.of(str));
	}
	//for each iterator in this map strings with rulled one with counter 
	for(List<String> group: groups.values()){
		int count = 0;
		String temp;
		for(int i=0;i<group.size();i++){
			if(!isAnagram(group[i], group[i+1]){
				
			}
		}
	}
    }
}
