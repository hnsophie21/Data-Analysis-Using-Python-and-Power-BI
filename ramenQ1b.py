

"""
Created on Thu Nov 19 12:08:11 2026

@author: hemanageshwaran

"""

"""
Q1(b) Prepare the ramen data
Data file:  			ramenRatings.csv (unedited)
Create Python file:	ramenQ1b.py

Tasks:

1.	Read the data from the CSV file into a DataFrame and display the first five rows.
2.	Add a column to the DataFrame that stores the average rating for each country.  Then, display the first five rows and verify that the column was added and that its values appear to be correct.
3.	Group the data by the Country and Style columns and get the mean.  
4.	Write a function that takes a row as input and returns a shortened version of the values in the Variety column.  The values should consist of the first two words of the variety name, followed by a space and an ellipsis.  Hint: you will need to split the values into a list of words, get the first two words in the list, add the ellipsis to the list, and then join the words in the list.
5.	Apply the function you wrote to the DataFrame, and store the results in a column named ShortVariety.  Display the first five rows to ensure this works.
6.	Set an index on the Brand column and display the first five rows of data.
7.	Reset the index to its default.
"""


import pandas as pd

# Get the data
# Read a CSV file from folder

print("Read a CSV file from the Local")
Ramen_Rating = pd.read_csv('ramenRatings.csv')
print(Ramen_Rating)
print()

#Convert CSV file data frame
Ramen_Rating_df = pd.DataFrame(Ramen_Rating)
print("Ramen rating CSV converted to Ramen Rating data frame ")
print()
#Displays data frame
print(Ramen_Rating_df) 
print()

# display the first five rows
print(Ramen_Rating_df.head())
print()

# Add the average Stars rating for each Country.
# groupby function groups the data set based on Country and select stars whereas transform() returns one average value for every row in that country.
print("Average rating")
Ramen_Rating_df["AverageRating"] = Ramen_Rating_df.groupby("Country")["Stars"].transform("mean")
print(Ramen_Rating_df.head())
print()
# Group the data by Country and Style, and calculate the mean of average ratings or stars.
print("Mean of Stars based on country and style group")
mean_country_style = Ramen_Rating_df.groupby(["Country", "Style"])["Stars"].mean()
print(mean_country_style)
print()

#Write a function that takes a row as input and returns a shortened version of the values in the Variety column. 
# The values should consist of the first two words of the variety name, followed by a space and an ellipsis.  
#Hint:you will need to split the values into a list of words, get the first two words in the list, add the ellipsis to the list, and then join the words in the list.
# Create a function that takes one row and shortens its Variety value.
def short_variety(row):
    #Builtin function .Split() function is used to split the Values of Variety into multiple words wherever space is present
    words = row["Variety"].split() 
    short_words = words[:2] #gets first 2 words from words and stores into shot_words
    short_words.append("...") #append ellipsis in the short_words
    short_variety = " ".join(short_words) # join the short words and ellipsis and store the word into short variety
    return short_variety #return the value of short variety

#Apply the function to every row and save the result in ShortVariety.
def main():
    #using apply built in function the above short_variety functions is being appling to the data frame , axis=1 applies the function to each row of the DF
    Ramen_Rating_df["ShortVariety"] = Ramen_Rating_df.apply(short_variety, axis=1)
    print("Short variety")
    print(Ramen_Rating_df.head())
    print()
    
main()

 
#Set Brand as the index and display the first five rows.
#set_index() using this pandas function Brand is set as index of the dataframe
Ramen_Rating_df = Ramen_Rating_df.set_index("Brand")
print("Brand set as Index")
print(Ramen_Rating_df.head())
print()

#Reset the index back to the default numbered index.
Ramen_Rating_df = Ramen_Rating_df.reset_index()
print("reset index value")
print(Ramen_Rating_df.head())
print()
