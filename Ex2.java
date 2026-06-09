import java.util.Scanner;

class Ex2
{
	public static void main(String args[])
	{
		Scanner sc=new Scanner (System.in);
		int amt,temp;
		System.out.println("enter your amount=>");
		amt=sc.nextInt();

		temp=amt/2000;
		System.out.println("2000="+temp);
		amt=amt%2000;
		
		temp=amt/500;
		System.out.println("500="+temp);
		amt=amt%500;
		
		temp=amt/100;
		System.out.println("100="+temp);
		amt=amt%100;

		temp=amt/50;
		System.out.println("50="+temp);
		amt=amt%50;

		temp=amt/20;
		System.out.println("20="+temp);
		amt=amt%20;

		temp=amt/10;
		System.out.println("10="+temp);
		amt=amt%10;
		
	}
}