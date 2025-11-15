# importing libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
# load dataset
df = pd.read_csv(r"C:\Users\ANJU\Downloads\customer_support_tickets.csv")
#avoid error
df.columns=df.columns.str.strip().str.lower().str.replace('','_')
#print first few rows
print(df.head())
#print last few rows
print(df.tail())
#printing all the column names
print(df.columns)
#to know row and column size
print(df.shape)
#renaming columns
df.columns=['ticket_id','customer_name','customer_email','customer_age','customer_gender','product_purchased','date of purchase','ticket_type','ticket_subject','ticket_description','ticket_status','resolution','ticket_priority','ticket_channel','first_response_time','time_to_resolution','customer_satisfaction_rating']
#CHECKING FOR NULL VALUES
print(df.isnull().sum())
#total number of tickets
total_tickets=df['ticket_id'].nunique()
# number of unique customers
total_customers=df['customer_name'].nunique()
#number of unique product purchased
total_products=df['product_purchased'].nunique()
#average customer age
average_age=df['customer_age'].mean()
#gender distribution
gender_distribution=df['customer_gender'].value_counts()
#display result
print("DATA SUMMARY")
print(f"total number of tickets:{total_tickets}")
print(f"number of customers:{total_customers}")
print(f"number of products purchased:{total_products}")
print(f"average customer age:{average_age:.2f}")
print("\nGENDER DISTRIBUTION:")
print(gender_distribution)

#convert date column to datetime format
df['date of purchase']=pd.to_datetime(df['date of purchase'])
#tickets raised per day
tickets_per_day=df.groupby(df['date of purchase'].dt.date)['ticket_id'].count()
#tickets raised per month
ticket_per_month=df.groupby(df['date of purchase'].dt.to_period('M'))['ticket_id'].count()
#tickets raised per year
ticket_per_year=df.groupby(df['date of purchase'].dt.year)['ticket_id'].count()

#display result
print("tickets per day:\n",tickets_per_day)
print("\nticket per month:\n",ticket_per_month)
print("\ntickets per year:\n",ticket_per_year)
# 1️⃣ Count of tickets by Type
tickets_by_type = df['ticket_type'].value_counts()

# 2️⃣ Count of tickets by Status
tickets_by_status = df['ticket_status'].value_counts()

# 3️⃣ Tickets by Priority
tickets_by_priority = df['ticket_priority'].value_counts()

# 4️⃣ Tickets by Channel
tickets_by_channel = df['ticket_channel'].value_counts()

# Display results
print("🎟️ Tickets by Type:\n", tickets_by_type)
print("\n📋 Tickets by Status:\n", tickets_by_status)
print("\n⚡ Tickets by Priority:\n", tickets_by_priority)
print("\n💬 Tickets by Channel:\n", tickets_by_channel)
plt.figure(figsize=(12,8))

# Ticket Type
plt.subplot(2,2,1)
tickets_by_type.plot(kind='bar', color='YELLOW')
plt.title("Tickets by Type")
plt.ylabel("Count")

# Ticket Status
plt.subplot(2,2,2)
tickets_by_status.plot(kind='bar', color='RED')
plt.title("Tickets by Status")

# Ticket Priority
plt.subplot(2,2,3)
tickets_by_priority.plot(kind='bar', color='salmon')
plt.title("Tickets by Priority")
plt.ylabel("Count")

# Ticket Channel
plt.subplot(2,2,4)
tickets_by_channel.plot(kind='bar', color='violet')
plt.title("Tickets by Channel")

plt.tight_layout()
plt.show()
# to visual gender
import matplotlib.pyplot as plt

gender_distribution.plot(kind='bar', color='green')
plt.title("Gender Distribution of Customers")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.show()
# Tickets per month chart
ticket_per_month.plot(kind='line', marker='o', title='Tickets Raised Per Month', figsize=(8,4))
plt.ylabel("Number of Tickets")
plt.xlabel("Month")
plt.show()




