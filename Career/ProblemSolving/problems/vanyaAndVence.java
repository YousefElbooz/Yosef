

import java.util.Scanner;

class vanyaAndVence {
	public void calcWidth(int nums,int v_hight){
	        Scanner scanner = new Scanner(System.in);
		int width = 0;
		for(int i = 0;i<nums;i++){
			int temp = scanner.nextInt();
			if (temp<=v_hight){
				width++;
			}else{
				width+=2;
			}
		}
		System.out.println(width);
		scanner.close();
	}
}

