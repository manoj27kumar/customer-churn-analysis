#import the required libraries
import pandas as pd
from database import engine
#load the data
query = "SELECT * FROM customers"

df = pd.read_sql(query, engine)
#preview the data
print(df.head())
#check the shape
print(df.shape)
#view the columns
print(df.columns)

#check data types
print(df.info)

#summary statistics
print(df.describe())

#missing values
print(df.isnull().sum())

