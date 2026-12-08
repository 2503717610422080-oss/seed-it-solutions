/**
 * Problem: Q0.143 - Read and Print Array Elements
 * Category: General
 * Difficulty: Medium
 * Platform: SEED-IT Platform (https://seed-it.com)
 * Date Solved: 2026-12-08
 * Language: java
 * Test Cases: 26 / 30 Passed (88%)
 */

import java.util.Scanner;

public class Main {
    public static void main(String[] args) 
    {
        Scanner sc = new Scanner(System.in);
        int n=sc.nextInt();
        int[] a=new int[n];
        for(int i=0;i<n;i++)
        {
            a[i]=sc.nextInt();
        }
        for(int i=0;i<n;i++)
        {
            System.out.print(a[i]);
            if(i<n-1)
                System.out.print(" ");

        }// Write your solution here
    }
}
