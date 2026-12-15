public class loop {
    public static void main(String[] args) {
    int n= 5;

    System.out.println("Square Pattern example :");

    for (int i=0;i<n;i++){
        for (int j=0;j<n;j++) {
            System.out.print("*");
        }
        System.out.println("");
    }
    

    System.out.println(" Increment Pattern example :");

    for (int i=0;i<n;i++){
        for (int j=0;j<i;j++) {
            System.out.print("*");
        }
        System.out.println("");
    }


    System.out.println("Decrement Pattern example :");

     for (int i=0;i<n;i++){
        for (int j=i;j<n;j++) {
            System.out.print("*");
        }
        System.out.println("");
    }

    System.out.println(" Triangle Pattern example :");

    for (int i=0;i<n;i++){
        for (int j=i;j<n;j++) {
            System.out.print(" ");
        }
        for(int j=0;j<i;j++){
           System.out.print(" *");
        }
        System.out.println();
    }


    System.out.println(" Triangle Pattern (Upwards) - example :");
    int m= 15;
    for (int i=0;i<m;i++){
        for (int j=i;j<m;j++) {
            System.out.print(" ");
        }
        for(int j=0;j<i;j++){
           System.out.print(" *");
        }
        System.out.println();
    }

    System.out.println(" Triangle Pattern (Downwards)- example :");
       for (int i=0;i<m;i++){
        for (int j=i;j<m;j++) {
            System.out.print(" ");
        }
        for(int j=i;j<m;j++){
            System.out.print(" *");
        }
        System.out.println();
    }

}
}
