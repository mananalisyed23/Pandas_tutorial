#===================================
#---- Exercise 1
#===================================
# finding pokemon from data frame by taking user's input
from tokenize import group

import pandas as pd

df =pd.read_csv('data.csv', index_col ='Name')

pokemon = input("Enter Pokemon Name: ") # taking input from user

try:
    print(df.loc[pokemon]) # finding Pokémon from data frame and printing
except:
    print(f"{pokemon} not found")

#===================================
# Filtering data
#==================================
#---It means keeping only those rows which match a condition

df = pd.read_csv('data.csv')

#tall_pokemon= df[df['Height']>=2]
water_pokemon =df[(df["Type1"]=="Water")  | (df["Type2"]=="Water")]

#print(tall_pokemon)
print(water_pokemon)

