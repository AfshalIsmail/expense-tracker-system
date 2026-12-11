# =====Menu====
expenses=[]
while True:


   print("1,add expense")
   print("2,View expense")
   print("3,Search by category")
   print("4,delete expense")
   print("5,Total spending")
   print("6,Highest category")
   print("7,average expense")
   print("8,update")
   print("9,Exit")
 

   Choice=input("Enter your choice")
   
   if Choice=="1":
        name=input("Enter name of  the item:")
        category=input("Enter the item category:")
        amount=int(input("Enter the amount spent:"))
        date=input("Enter date(DD/MM/YYYY):")

       
        expense={
        "Name":name,
        "Category":category,
         "Amount":amount,
         "Date":date

}
        expenses.append(expense)




   elif Choice=="2":
       print("===Expense record===")
       for expense in expenses:
           print(f"Name:{expense['Name']}")
           print(f"Category:{expense['Category']}")
           print(f"Amount:{expense['Amount']}")
           print(f"Date:{expense['Date']}")
           print("==============")
       

   elif Choice=="3":
       search_roll=input("Enter the category")
       Found=False
       for expense in expenses:
           if expense['Category']==search_roll:
               print(f"Name:{expense['Name']}")
               print(f"Category:{expense['Category']}")
               print(f"Amount:{expense['Amount']}")
               print(f"Date:{expense['Date']}")
               print("=========")
               Found=True
               
           
       if not Found:
               print("Expense not found")
       
   elif Choice=="4":
       search_roll=input("Enter category")
       Deleted=False 
       for i,expense in enumerate(expenses):
           if expense['Category']==search_roll:
               expenses.pop(i)
               Deleted =True
               print("expense deleted successfully") 
               break
           
       if not Deleted:
               print("expense not deleted")

   elif Choice=="5" :
       total_spending=0
       for expense in expenses:
           total_spending+=expense['Amount']
           
       print("Total spending:",total_spending)

                  

   elif  Choice=="6":
       Highest=expenses[0]
       for expense in expenses:
           if expense['Amount']>Highest['Amount']:
               Highest=expense

       print("Highest expense")
       print(f"Name:{Highest['Name']}")
       print(f"Category:{Highest['Category']}")
       print(f"Amount:{Highest['Amount']}")
       print(f"Date:{Highest['Date']}")
               
   elif Choice=="7":
       total_spending=0
       for expense in expenses:
           total_spending=total_spending +expense['Amount']
       Average=total_spending/len(expenses)
       print("Average Spending:",Average)

   elif Choice=="8":
       search_category=input("Enter Category")
       new_name=input("Enter new name:")
       new_amount=int(input("Enter new amount"))
       new_date=input("Enter new date")
       for expense in expenses:
           if expense['Category']==search_category:
               expense.update({"Name":new_name,"Amount":new_amount,"Date":new_date})
       

   elif Choice=="9":
       print("Goodbye")
       break