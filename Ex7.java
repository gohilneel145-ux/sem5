import java.util.Scanner;
class Ex7
{
	public static void main(String args[])
	{
		Scanner sc=new Scanner (System.in);
		int a;
		System.out.println("Enter character");
		a=sc.nextInt();
		if(a== 'a' || a=='e' || a=='i' || a=='o' || a=='u' )
			System.out.println(a + "is vowel");
		else
			System.out.println(a + "is consonant");
	}
}

