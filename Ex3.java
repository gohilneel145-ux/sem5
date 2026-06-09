import java.util.Scanner;

class Ex3
{
	public static void main(String args[])
	{
		Scanner sc=new Scanner (System.in);
		int min,time;
		System.out.println("enter your minutes=>");
		min=sc.nextInt();

		time=min/60;
		System.out.println("hrs=>"+time);
		min=min%60;

		System.out.println("min=>"+min);
		min=min%60;


	}
}




		
