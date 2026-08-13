#expense tracker project 
#expense tracker (personal finance management tool)
#date,category, description and amount (expenses)
#view all the recorded expense in a clean format
#calculate total spending so far.
#exit program gracefully when the user chooses to.
#all tasks must be implemented using loops,if-else,list,dictonaries only.no user define functions or file handling should be used.

expenseslist=[]#list of all  expenses in form of dictionary
print("Welcome to Expense Tracker:")
while True:
    print("======MENU=====")
    print("1.Add Expense")
    print("2. View All Expenses")
    print("3.View Total Khrcha")
    print("4.Exit")
    choice=int(input("please enter your choice:"))
    #ADD EXPENSES
    if choice==1:
        date=input("Enter date of expense:")
        category=input("Enter type of expense(food,travel,makeup,book...):")
        description=input("Enter description of product expense(other details):")
        amount=float(input("Enter the amount:"))

        expense={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }
        expenseslist.append(expense)
        print("\n DONE BRO...expenses added successfully.")
    #VIEW ALL EXPENSES
    elif choice==2:
        if(len(expenseslist)==0):
            print("Go Add Expenses.")
        else:
            print("===== This is your Expense =====")
            count=1
            for each_expense in expenseslist:
                print(f"expense  {count}->{each_expense["date"]},{each_expense["category"]},{each_expense["description"]},{each_expense["amount"]}")
                count+=1
    #3 VIEW TOTAL SPENDING
    elif(choice==3):
        total=0
        for eachtotal in expenseslist:
            total=total+eachtotal["amount"]
        print("TOTAL SPENDING:",total)
    #4 EXIT
    elif(choice==4):
        print("THANK YOU FOR USING OUR SYSTEM...")
        break
    else:
        print("INVALID CHOICE.TRY AGAIN!")
        