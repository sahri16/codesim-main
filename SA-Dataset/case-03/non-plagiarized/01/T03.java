
import java.util.Scanner;

/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */


public class T03 {
    public static void main(String[] args){
        
        Scanner sc = new Scanner(System.in);
        
        System.out.print("Enter weight in pounds: ");
        int weight = sc.nextInt();
        System.out.print("Enter feet: ");
        int feet = sc.nextInt();
        System.out.print("Enter inches: ");
        int inches = sc.nextInt();
        
        int height = feet * 12 + inches;
        double bmi = weight * 0.45359237 / ((height * 0.0254) * (height * 0.0254));
        
        System.out.println("BMI is " + bmi);
        
        if(bmi < 18.5){
            System.out.println("Underweight");
        }else if(bmi >= 18.5 && bmi < 25){
            System.out.println("Normal");
        }else if(bmi >= 35){
            System.out.println("Obese");
        }
        
    }
}
