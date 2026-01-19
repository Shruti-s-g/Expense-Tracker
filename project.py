# Expense tracker project

expensesList=[] # list of expenses
print("Welcome to Expense Tracker:")

while True:
    print("===MENU===")
    print("1. Add Expense")
    print("2. View All Expenses:")
    print("3. View total spending:")
    print("4. Exit")

    choice=int(input("Please enter your choice:"))

#1.Add Expense
    if(choice==1):
        Date=input("On which date you spent?")
        Category=input("Enter the category:(Ex:Food,travel,Makeup,Stationary):")
        Description=input("Give more detail:")
        amount=float(input("Enter the amount:"))

        expense={"Date":Date,
                "Category":Category,
                "Description":Description,
                "Amount":amount}
        expensesList.append(expense)
        print("Expenses added successfully")
    

#2.View all expenses
    elif(choice==2):
        if(len(expensesList)==0):
            print("No expenses added")
        else:
            print("===These are your expenses===")
            count=1
            for i in expensesList:
                print(f"Expense number{count}->{i['Date']},{i['Category']},{i['Description']},{i['Amount']}")
                count=count+1

#3.View Total spending
    elif(choice==3):
        total=0
        for i in expensesList:
            total=total+i["Amount"]

        print("Total expense=",total)    

#4.Exit
    elif(choice==4):
        print("Thankyou")
        break

    else:
        print("Invalid Choice.Try again")    


