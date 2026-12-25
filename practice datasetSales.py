
import pandas as pd
import numpy as np  
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\Hitesh\Downloads\SAMPLE - SUPERSTORE.csv",encoding='latin-1')  # Load your dataset here

print(df.head())  # Display the first few rows of the dataset
print(df.info())  # Display information about the dataset
print(df.isnull().sum())  # Check for missing values in the dataset

#checking for duplicates
print('Duplicates:', df.duplicated().sum())

df= df.drop_duplicates()  # Drop duplicate rows from the dataset


print(df.describe())  # Display summary statistics of the dataset
print(df.shape)  # Display the shape of the dataset

df['Order Date'] = pd.to_datetime(df['Order Date'])  # Convert 'Order Date' column to datetime format
df['Ship Date'] = pd.to_datetime(df['Ship Date'])  # Convert 'Ship Date' column to datetime format

print(df.dtypes)  # Display data types after conversion

print("Total Sales:", df["Sales"].sum())

print("Total Profit:", df["Profit"].sum())

print("Average Sales:", df["Sales"].mean())

print("Total Quantity:", df["Quantity"].sum())

print("Average Discount:", df["Discount"].mean())

category_sales = df.groupby('Category')['Sales'].sum() # Group by 'Category' and sum 'Sales'
print(category_sales)  # Display total sales by category

region_profit = df.groupby('Region')['Profit'].sum()  # Group by 'Region' and sum 'Profit'
print(region_profit)  # Display total profit by region

category_sales.plot(kind='bar')
plt.title('Sales by Product Category')  # Set the title of the plot
plt.xlabel('Category')  # Set the x-axis label  
plt.ylabel('Total Sales')  # Set the y-axis label
plt.show()  # Display the plot 

#total sales
total_sales = df['Sales'].sum()  # Calculate total sales
print("Total Sales:", total_sales)  # Display total sales

total_profit = df['Profit'].sum()  # Calculate total profit
print("Total Profit:", total_profit)  # Display total profit

print("Product Category with Maximum Sales:", category_sales.idxmax())  # Display the product category with the maximum sales
print("Region with Maximum Profit:", region_profit.idxmax())  # Display the region with the maximum profit

sub_category_sales = df.groupby('Sub-Category')['Sales'].sum()  # Group by 'Sub-Category' and sum 'Sales'
print(sub_category_sales.sort_values(ascending=False))  # Display total sales by sub-category sorted in descending order

category_profit = df.groupby('Category')['Profit'].sum()  # Group by 'Category' and sum 'Profit'
print(category_profit)  # Display total profit by category

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

monthly_sales.plot(figsize=(12,5))

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid()
plt.show() # Display the plot

discount_profit = df.groupby("Discount")["Profit"].sum()  # Group by 'Discount' and sum 'Profit'
print(discount_profit)  # Display total profit by discount

correlation = df[["Sales", "Profit","Discount"]].corr() # Calculate the correlation matrix for 'Sales', 'Profit', and 'Discount'
print(correlation)  # Display the correlation matrix

plt.figure(figsize=(8,5))
sns.heatmap(correlation, annot=True, cmap='coolwarm', fmt=".2f")  # Create a heatmap of the correlation matrix
plt.title("Correlation Matrix")
plt.show()  # Display the heatmap

sns.scatterplot(data=df,x="Discount",y="Profit") # Create a scatter plot of 'Discount' vs 'Profit'
plt.title("Relationship between Discount and Profit")
plt.show()  # Display the scatter plot


segment_sales=df.groupby('Segment')['Sales'].sum()  # Group by 'Segment' and sum 'Sales'
print(segment_sales)  # Display total sales by segment

segment_profit = df.groupby("Segment")["Profit"].sum() 
print(segment_profit.sort_values(ascending=False))

region_sales = df.groupby("Region")["Sales"].sum()  # Group by 'Region' and sum 'Sales'
print(region_sales.sort_values(ascending=False))      # Display total sales by region

