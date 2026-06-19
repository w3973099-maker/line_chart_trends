# Line Chart Trend

#import pandas library and matplotlib module 
import pandas as pd
import matplotlib.pyplot as plt

# Create empty list named months and sales
months = []
sales = []


while True :
    print("Line Chart Trend")
    print("-----------------------")

    # Ask user if they want to load data from files or manually insert the data
    option = input("Load your sales data from file ? Enter (Y/N) : ")

    if option.upper() == "Y" :
        #Ask user to enter the file name
        filename = input("Please enter your file name : ")

        # Read the csv file and store into variable df

        try:
           df = pd.read_csv(filename)
        except FileNotFoundError:
           print("File not found! Please try again.")
           continue

        #Create line charts using the data from file 
        plt.plot(df['Month'],df['Sales'])
        plt.xlabel("Month")
        plt.ylabel("Total Sales(RM)")
        plt.title("Monthly Sales Report 2026")
        plt.show()

    elif option.upper == "N" :
        while True : 

            # Ask user the month and the sale of the month
            month = input("Please enter the month : ")
            sale = float(input("Please enter the sale of the month :RM "))

            # Enter the month and sale entered by user into the empty list
            months.append(month)
            sales.append(sale)
            
            # Ask user if they want to continue add the sales data
            option = input("Still want to continue ? Enter (Y/N) : ")
            if option.upper() == "N" :
                break 

        plt.plot(months,sales) 
        plt.xlabel("Month")
        plt.ylabel("Total Sales(RM)")
        plt.title("Monthly Sales Report 2026")
        plt.show()      
    
    else : 
        print("Please enter (Y/N) only")
        continue 


    # Ask user if they want to continue suing this programme or quit 
    choose = input("Enter 'Y' to continue using this programme otherwise enter 'N' : ")

    if choose.upper() == "N" :
        break 

print("Thank you for using our programme !!")
        