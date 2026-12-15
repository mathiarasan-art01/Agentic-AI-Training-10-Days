import java.util.*;
public class array {
    public static void main(String[] args) {
        Scanner scan = new Scanner(System.in);
        System.out.println("Enter the Array size :");
        int n= scan.nextInt();
        System.out.println("Enter the Array :");
        int a[] =new int[n];
        for (int i=0;i<n;i++){
            a[i] =scan.nextInt();
        }
        for (int i=0;i<n;i++){
            System.out.println(a[i]);

    }
}
}
