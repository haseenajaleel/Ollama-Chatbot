package main

import "fmt"

func main() {

	var a, b int64
	var operator, choice string

	for {

		fmt.Print("Enter the first number: ")
		fmt.Scan(&a)

		fmt.Print("Enter the second number: ")
		fmt.Scan(&b)

		fmt.Print("Enter operation (+, -, *, /, %): ")
		fmt.Scan(&operator)

		switch operator {

		case "+":
			fmt.Println("Addition =", a+b)

		case "-":
			fmt.Println("Subtraction =", a-b)

		case "*":
			fmt.Println("Multiplication =", a*b)

		case "%":
			fmt.Println("Modulus =", a%b)

		case "/":
			if b == 0 {
				fmt.Println("Division not possible")
			} else {
				fmt.Println("Division =", a/b)
			}

		default:
			fmt.Println("Invalid operator")
		}

		fmt.Print("Do you want to continue? (y/n): ")
		fmt.Scan(&choice)

		if choice == "n" {
			break
		}
	}
}