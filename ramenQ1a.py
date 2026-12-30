# -*- coding: utf-8 -*-

"""
Created on Thu Nov 5 11:43:09 2026

@author: hemanageshwaran

"""
"""
Q1(a) Clean the ramen data							[Q1 20%]
Data file:			ramenRatings.csv (unedited)
Create Python file:	ramenQ1a.py

Tasks:
1.	Read the data from the CSV file into a DataFrame and display the data to get a count of the number of rows.
2.	Rename the Stars column to Rating.
3.	Convert the Style column to the category type.
4.	Drop the country column.
5.	Check that the changes were applied to the DataFrame.
6.	Rename the Brand column to Company and the Variety column to Product.
7.	Use the duplicated() method to display all rows with duplicate Company/Product combinations.
8.	Drop all rows with duplicate Company/Product combinations except for the first row in each set.  Then, display the data to get a count of the number of rows, and compare that with the original number of rows to see how many were dropped.
9.	Drop any rows that have missing values.
10.	Check to ensure all changes were applied.

"""

import pandas as pd

#FILENAME = "ramenRatings.csv" #Importing csv file not required as pandas is being used in this file

# Get the data
# Read a CSV file from folder
print("Read a CSV file from the Local")
Ramen_Rating = pd.read_csv('ramenRatings.csv')
print(Ramen_Rating)
print()

#Convert CSV file data frame
"""Pd.DataFrame a pandas function is used to convert csv into data frame for analysis"""
Ramen_Rating_df = pd.DataFrame(Ramen_Rating)
print("Ramen rating CSV converted to Ramen Rating data frame ")
print()
print(Ramen_Rating_df) #Displays data frame
print()
print("Display the attributes and data types")
print()
print("Data Types")
print(Ramen_Rating_df.dtypes) #Displays data types of the columns
print("Column names")
print(Ramen_Rating_df.columns) #Displays column names in the data frame
print()


#Display count of the rows in the data frame
print()
print("Display the data read from the file")
print(Ramen_Rating_df.head(5) ) # displays the first 5 rows
print(Ramen_Rating_df.tail(5))  # displays the last 3 rows
print()
print("Count of the rows")
print(len(Ramen_Rating_df))


#Rename stars column to Rating
print("Rename star to rating")
Ramen_Rating_df = Ramen_Rating_df.rename(columns = {'Stars' : 'Rating'})
print(Ramen_Rating_df)

#Convert Style column to Category
print("Convert Style column into Category data type")
Ramen_Rating_df['Style'] = Ramen_Rating_df['Style'].astype('category')
print(Ramen_Rating_df.dtypes) 


#Drop or remove the Country column
print("Drop country column")
Ramen_Rating_df = Ramen_Rating_df.drop(columns=['Country'])
#Rename Brand column to company 
print("Rename Brand to Company & Vareirty to Product")
Ramen_Rating_df = Ramen_Rating_df.rename(columns = {'Brand' : 'Company','Variety' : 'Product'})
#Verify the above changes
print(Ramen_Rating_df.columns)

#Identify duplicated rows with company, product combination
duplicates = Ramen_Rating_df.duplicated(['Company', 'Product'], keep=False)
print(Ramen_Rating_df[duplicates])
print()
print("Total Count of the rows : " + str(len(Ramen_Rating_df)))
print()

#drop duplicates except the first row
Ramen_Rating_df = Ramen_Rating_df.drop_duplicates(subset=['Company', 'Product'],keep='first')
duplicates = Ramen_Rating_df.duplicated(['Company', 'Product'], keep=False)
print("duplicated records")
print(Ramen_Rating_df[duplicates])
print()
print("Count of the rows : " + str(len(Ramen_Rating_df)))
print()


# Find rows and columns with missing values
missing_rows = Ramen_Rating_df.isnull().any(axis=1)
missing_columns = Ramen_Rating_df.isnull().any(axis=0)
# Display all rows containing missing values
print("Find missing rows and columns")
print(Ramen_Rating_df[missing_rows])
print(Ramen_Rating_df.loc[:, missing_columns])
print("Drop missing rows and columns")
Ramen_Rating_df = Ramen_Rating_df.dropna() # remove NA rows and columns
print()
print(len(Ramen_Rating_df))
print("End of the program")




