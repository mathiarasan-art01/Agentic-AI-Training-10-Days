import java.util.*; 
public class conditional {
    public static void main(String[] args) {
        Scanner scan = new Scanner (System.in);
        System.out.println("Enter the Four values :");
        int a = scan.nextInt();
        int b = scan.nextInt();
        int c = scan.nextInt();
        int d = scan.nextInt();

        if (a>b && c<a && d<a ){
            System.out.println("A is greater");
        }
        else if(b>c && b<a && b<d ){
            System.out.println("B is greater");
        }
        else if(c>a && b<c && d<c ){
            System.out.println("C is greater");
        }
        else{
            System.out.println("D is Greater");
        }
    }
}
