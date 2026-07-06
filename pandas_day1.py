import pandas as pd

# ============================
# Pandas Series using a List
# ============================

data = [100, 102, 104]      # Create a list of values

# Create a Series with custom index values
series = pd.Series(data, index=[1, 2, 3])

series.loc[1] = 230         # Change value at label/index 1
series.iloc[0] = 240        # Change first value using position (0th index)

print(series)

# Print only values greater than 100
print(series[series > 100])


# ============================
# Pandas Series using Dictionary
# ============================

calories = {
    'Day1': 2300,
    'Day2': 2400,
    'Day3': 2100
}

# Dictionary keys automatically become index labels
series = pd.Series(calories)

series.loc['Day1'] += 300   # Increase Day1 calories by 300

print(series)

# Print only days where calories are greater than 2300
print(series[series > 2300])


# ============================
# Creating a DataFrame
# ============================

# Dictionary containing two columns
data = {
    'Name': ['Manan', 'Saleh', 'Ali'],
    'Age': [23, 20, 19]
}

# Create DataFrame with custom row labels
df = pd.DataFrame(
    data,
    index=["Person1 :", "Person2 :", "Person3 :"]
)

# Add a new column
df["Job"] = ['Teacher', 'AI Engineer', 'Student']


# ============================
# Adding One New Row
# ============================

new_row1 = pd.DataFrame(
    [{
        'Name': 'Moona',
        'Age': 22,
        'Job': 'Fashion Designer'
    }],
    index=['Person4 :']
)

# Combine original DataFrame with the new row
df = pd.concat([df, new_row1])

print(df)


# ============================
# Adding Multiple Rows
# ============================

new_row2 = pd.DataFrame(
    [
        {
            'Name': 'Sana',
            'Age': 21,
            'Job': 'Artist'
        },
        {
            'Name': 'Zohaib',
            'Age': 24,
            'Job': 'Web Developer'
        }
    ],
    index=['Person5 :', 'Person6 :']
)

# Append the new rows to the DataFrame
df = pd.concat([df, new_row2])

print(df)

# Print all information of Person1
print(df.loc['Person1 :'])


# ============================
# Reading Data from CSV File
# ============================

# Read data from CSV file
df = pd.read_csv('data.csv')

print(df)                   # Prints first 5 and last 5 rows if dataset is large
print(df.to_string())       # Prints the entire DataFrame


# ============================
# Selecting Columns
# ============================

# Print only the Name column
print(df['Name'].to_string())

# Print multiple selected columns
print(df[['Name', 'Height', 'Weight']].to_string())


# ============================
# Selecting Rows
# ============================

# Make the Name column the index
df = pd.read_csv('data.csv', index_col='Name')

# Print complete row for Charizard
print(df.loc['Charizard'])

# Print only Height and Weight of Pikachu
print(df.loc['Pikachu', ['Height', 'Weight']])

# Print Height and Weight from Pikachu to Charizard (inclusive)
print(df.loc['Pikachu':'Charizard', ['Height', 'Weight']])

# Select rows and columns using integer positions
# Rows: 0 to 10 with step of 2 (0,2,4,6,8,10)
# Columns: first 3 columns (0,1,2)
print(df.iloc[0:11:2, 0:3])