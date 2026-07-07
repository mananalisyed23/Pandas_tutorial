#==========================================
# Aggregate functions for whole dataframe
#==========================================

#---Reducing a set of values into a single summary value
import pandas as pd
df = pd.read_csv('data.csv')

# these are applied to whole data frame numeric values

print("Mean of values are : ")
print(df.mean(numeric_only=True))
print("Sum of values are : ")
print(df.sum(numeric_only=True))
print("Minimum value is : ")
print(df.min(numeric_only=True))
print("Maximum value is : ")
print(df.max(numeric_only=True))
print("Total values are : ")
print(df.count())

#=======================
# For single column
#=======================

print("Mean of height is : ")
print(df['Height'].mean()) # we did not pass numeric_only because height is by default numeric column
print("Sum of height is : ")
print(df['Height'].sum())
print("Minimum height is : ")
print(df['Height'].min())
print("Maximum height is : ")
print(df['Height'].max())
print("Total height values are : ")
print(df['Height'].count())

#===========================================================
# In Group by we can group any specific types and can apply
# aggregate functions specifically on those grouped values
#============================================================

group =df.groupby('Type1')

print("Mean of height in group type 1 is : ")
print(group['Height'].mean()) # we did not pass numeric_only because height is by default numeric column
print("Sum of height in group type 1  is : ")
print(group['Height'].sum())
print("Minimum height in group type 1 is : ")
print(group['Height'].min())
print("Maximum height in group type 1 is : ")
print(group['Height'].max())
print("Total height in group type 1  is : ")
print(group['Height'].count())

#===========================
# Data cleaning
#===========================

df = pd.read_csv('data.csv')

#-------> df =df.drop(columns=['Legendary','No']) # dropped column 'Legendary' and 'No'
df =df.dropna(subset=['Type2']) # it will remove the not available value's row in column type2 of dataframe

#---Fillna function
df=df.fillna({'Type2':'None'}) # this will fill not available values of type2 column as none

#---Fixing inconsistent values
df['Type1']=df['Type1'].replace({'Grass':'GRASS'}) #In dataframe replace value of row from Grass to GRASS inside column type1

#---Standardize text values
df['Name']=df['Name'].str.lower() # will set name column's value as lower case

#---Fixing data types
df['Legendary']=df['Legendary'].astype(bool) # This will change the datatype of column legendary from integer to bool

#---Removing Duplicate values
df =df.drop_duplicates()
print(df)




