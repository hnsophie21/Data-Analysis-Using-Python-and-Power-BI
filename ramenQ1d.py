
"""
Created on Thu Nov 20 09:13:12 2026

@author: hemanageshwaran
"""
"""
Q1(d) Plot the ramen data with Pandas

Data file:			ramenRatings.csv (unedited)
Create Python file: 	ramenQ1d.py
Tasks:

1.	Read the data from the CSV file into a DataFrame and display the first five rows.
2.	Create a histogram for the Stars column using the number of bins necessary to display the ratings for each quarter of a star.
3.	Create a KDE plot for the Stars column.
4.	Create a bar plot that shows the average number of stars by ramen style.  Group the data before you plot it.
5.	Create a bar plot that shows the total number of reviews for each ramen type.
6.	Create a bar plot that shows the highest score given to each ramen type.

"""

import pandas as pd
import matplotlib.pyplot as plt #importing matplotlib library to us plot function

# Get the data
# Read a CSV file from folder

print("Read a CSV file from the Local")
Ramen_Rating = pd.read_csv('ramenRatings.csv')
print(Ramen_Rating)
print()

#Convert CSV file data frame
#Read the CSV file and display the first five rows.
Ramen_Rating_df = pd.DataFrame(Ramen_Rating)
print("Ramen rating CSV converted to Ramen Rating data frame")
print()
#Displays data frame
print(Ramen_Rating_df) 
print()

# display the first five rows
print(Ramen_Rating_df.head())
print()

# Create a histogram. 20 bins cover 0 to 5 in steps of 0.25 (quarter stars).
Ramen_Rating_df["Stars"].plot.hist(bins=20, title="Ramen Ratings - Histogram") #using plot.hist function histogram is bein created
plt.xlabel("Stars")
plt.ylabel("Number of Reviews")
plt.show() #to display histogram

# Step 3: Create a KDE (density) plot for the Stars column.
#density plot is being plotted using density function
Ramen_Rating_df["Stars"].plot.density(title="Ramen Ratings - KDE") 
plt.xlabel("Stars")
plt.show()

# Step 4: Group by Style, calculate the average Stars, and create a bar plot.
average_by_style = Ramen_Rating_df.groupby("Style")["Stars"].mean()#calculating average mean
average_by_style.plot.bar(title="Average Stars by Ramen Style")
plt.xlabel("Style")
plt.ylabel("Average Stars")
plt.show()

# Step 5: Count the number of reviews for each Style and create a bar plot.
review_count = Ramen_Rating_df.groupby("Style")["Stars"].count()#counting the value using count function
review_count.plot.bar(title="Number of Reviews by Ramen Style")
plt.xlabel("Style")
plt.ylabel("Number of Reviews")
plt.show()

# Step 6: Find the highest Stars rating for each Style and create a bar plot.
highest_by_style = Ramen_Rating_df.groupby("Style")["Stars"].max()
highest_by_style.plot.bar(title="Highest Stars Rating by Ramen Style")
plt.xlabel("Style")
plt.ylabel("Highest Stars")
plt.show()
