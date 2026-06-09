import java.util.Scanner;
class Ex1
{
	public static void main (String args[])
	{
		Scanner sc=new Scanner(System.in);
		int n1,n2,ans;
		System.out.println("enter nember 1=>");
		n1=sc.nextInt();
		
		System.out.println("enter nember 2=>");
		n2=sc.nextInt();
 		ans=n1+n2;
		System.out.println("sum of two no is "+ans);
	}
}