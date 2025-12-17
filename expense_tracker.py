import pandas as pd
data = {
    "Date":[],
    "Category":[],
    "Amount":[]
}
df= pd.DataFrame(data)
print("EXPENSE TRACKER")
n= int(input("How nany expenses do you want to enter?:"))
for i in range(n):
    print(f"\nEnter expense{i+1}")
    date=input("Date(YYYY-MM-DD)")
    category=input("Category:")
    amount=int(input("Enter amount spent:"))
    df.loc[len(df)]=[date,category,amount]
print("\nAll expense entered successfully.")
print(df)
print("\nTotal expenses by category:")
print(df.groupby("Category")["Amount"].sum())
df.to_csv("expenses.csv,index=False")
print("\nData saved to expenses.csv")
