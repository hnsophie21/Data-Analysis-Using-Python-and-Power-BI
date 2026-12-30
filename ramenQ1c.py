
"""
Created on Thu Nov 20 09:11:31 2026

@author: hemanageshwaran
"""
"""
Q1(c) Analyse the ramen data
Data file:			ramenRatings.csv (unedited)
Create Python file:	ramenQ1c.py

Tasks:

1.	Read the data from the CSV file into a DataFrame and display the first five rows.
2.	Group the data and get the average of the groups to produce a DataFrame 
3.	Group the data in the same way, but this time get both the average and the count.
4.	Create a pivot table that shows the average stars by ramen style for each country.
5.	Calculate the total number of stars for each country, and then rank the countries in descending order by total stars.
6.	Bin the stars into 11 bins.  Label the bins from 0.0 to 5.0 in increments of .5, and then display the count of the stars in each bin.
7.	Bin the stars data into five quantiles.  Give each bin a descriptive label, and then display the count of the stars in each bin.

"""

import pandas as pd
import numpy as np



# Get the data
# Read a CSV file from folder

print("Read a CSV file from the Local")
Ramen_Rating = pd.read_csv('ramenRatings.csv')
print(Ramen_Rating)
print()

#Convert CSV file into data frame 
Ramen_Rating_df = pd.DataFrame(Ramen_Rating)
print("Ramen rating CSV converted to Ramen Rating data frame ")
print()
#Displays data frame
print(Ramen_Rating_df) 
print()
# Read the CSV file and display the first five rows.

#Display the first five rows
print(Ramen_Rating_df.head())
print()


#Group by Country and Style and calculate the average Stars rating.
#Group the data set based on contry and the style and calculating mean of the stars based on the group.
average_by_country_style = Ramen_Rating_df.groupby(["Country", "Style"])["Stars"].mean()
print(average_by_country_style) #using mean funstion the average value of the country & style group is calculated.

#Group in the same way and calculate both the mean and count.
average_and_count = Ramen_Rating_df.groupby(["Country", "Style"])["Stars"].agg(["mean", "count"])
print(average_and_count)

#Create a pivot table showing average Stars by Style for each Country.
#pivot_table() function of pandas is being used to re-arrange and summarize the data in the dataframe
ramen_rating_pivot = pd.pivot_table(
    Ramen_Rating_df,
    values="Stars",
    index="Country",
    columns="Style",
    aggfunc="mean"
)
print("ramen_rating_pivot")
print(ramen_rating_pivot)

#Add the Stars for each Country and sort from highest total to lowest.
total_stars = Ramen_Rating_df.groupby("Country")["Stars"].sum()
total_stars = total_stars.sort_values(ascending=False)
print("Total stars")
print(total_stars)

#Divide Stars into 11 bins and label them from 0.0 to 5.0 at frequency 0.5
bin_labels = np.arange(0.0, 5.1, 0.5) #numpy function arrange creates a sequence for numbers
Ramen_Rating_df["StarsBin"] = pd.cut(Ramen_Rating_df["Stars"], bins=11, labels=bin_labels)
print(Ramen_Rating_df["StarsBin"].value_counts().sort_index())

# Step 7: Divide Stars into five groups with approximately equal numbers of rows.
quantile_labels = ["Very low", "Low", "Average", "High", "Very high"]
#divide the data into quantiles using pandas function qcut
Ramen_Rating_df["StarsQuantile"] = pd.qcut(
    Ramen_Rating_df["Stars"],
    q=5,
    labels=quantile_labels
)
print(Ramen_Rating_df["StarsQuantile"].value_counts().sort_index())
