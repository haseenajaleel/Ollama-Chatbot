package main

import "fmt"

type BankAccount struct {
	Name    string
	AccNo   int
	Balance float64
}

func main() {

	var customers []BankAccount
	var choice int

	for {

		fmt.Println("\n========= BANK MANAGEMENT SYSTEM =========")
		fmt.Println("1. Add Account")
		fmt.Println("2. Deposit")
		fmt.Println("3. Withdraw")
		fmt.Println("4. Check Balance")
		fmt.Println("5. Display All Customers")
		fmt.Println("6. Exit")

		fmt.Print("Enter your choice: ")
		fmt.Scan(&choice)

		switch choice {

		// ------------------ Add Account ------------------
		case 1:

			var customer BankAccount

			fmt.Print("Enter Name: ")
			fmt.Scan(&customer.Name)

			fmt.Print("Enter Account Number: ")
			fmt.Scan(&customer.AccNo)

			fmt.Print("Enter Initial Balance: ")
			fmt.Scan(&customer.Balance)

			customers = append(customers, customer)

			fmt.Println("Account Created Successfully!")

		// ------------------ Deposit ------------------
		case 2:

			var accNo int
			var amount float64
			found := false

			fmt.Print("Enter Account Number: ")
			fmt.Scan(&accNo)

			for i := range customers {

				if customers[i].AccNo == accNo {

					fmt.Print("Enter Deposit Amount: ")
					fmt.Scan(&amount)

					if amount > 0 {
						customers[i].Balance += amount
						fmt.Println("Current Balance:", customers[i].Balance)
					} else {
						fmt.Println("Invalid Amount")
					}

					found = true
					break
				}
			}

			if !found {
				fmt.Println("Account Not Found")
			}

		// ------------------ Withdraw ------------------
		case 3:

			var accNo int
			var amount float64
			found := false

			fmt.Print("Enter Account Number: ")
			fmt.Scan(&accNo)

			for i := range customers {

				if customers[i].AccNo == accNo {

					fmt.Print("Enter Withdraw Amount: ")
					fmt.Scan(&amount)

					if amount <= 0 {
						fmt.Println("Invalid Amount")
					} else if customers[i].Balance >= amount {

						customers[i].Balance -= amount

						fmt.Println("Withdrawal Successful")
						fmt.Println("Remaining Balance:", customers[i].Balance)

					} else {

						fmt.Println("Insufficient Balance")

					}

					found = true
					break
				}
			}

			if !found {
				fmt.Println("Account Not Found")
			}

		// ------------------ Check Balance ------------------
		case 4:

			var accNo int
			found := false

			fmt.Print("Enter Account Number: ")
			fmt.Scan(&accNo)

			for _, customer := range customers {

				if customer.AccNo == accNo {

					fmt.Println("Name:", customer.Name)
					fmt.Println("Balance:", customer.Balance)

					found = true
					break
				}
			}

			if !found {
				fmt.Println("Account Not Found")
			}

		// ------------------ Display All Customers ------------------
		case 5:

			if len(customers) == 0 {

				fmt.Println("No Customers Found")

			} else {

				fmt.Println("\n----- Customer List -----")

				for _, customer := range customers {

					fmt.Println("----------------------------")
					fmt.Println("Name :", customer.Name)
					fmt.Println("Account No :", customer.AccNo)
					fmt.Println("Balance :", customer.Balance)
				}
			}

		// ------------------ Exit ------------------
		case 6:

			fmt.Println("Thank You!")
			return

		default:

			fmt.Println("Invalid Choice")
		}
	}
}