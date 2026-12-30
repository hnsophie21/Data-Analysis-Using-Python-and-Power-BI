"""
Created on Thu Nov 20 09:14:56 2026

@author: hemanageshwaran
"""
"""
Q1(e) Plot the ramen data with Seaborn

Data file:	ramenRatings.csv (unedited)
Python file: 	ramenQ1e.py
Tasks:

1.	Read the data from the CSV file into a DataFrame and display the first five rows.
2.	Create a bar plot to show the Stars by Style with a Seaborn specific method.
3.	Create a bar plot to show the Stars by Style with a Seaborn generic method.
4.	Modify the plot you created in task 3 above to use a custom title and x-axis label.
5.	Use the query() method to filter the data to contain only data for Japan, India, Taiwan, and US.  Plot the stars by style for each country on a subplot with two subplots per row.
6.	Modify the plot in task 5 above to have a custom title for each subplot. 

"""

import pandas as pd
import seaborn as sns #importing sseaborn lib
import matplotlib.pyplot as plt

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

# Step 2: Use Seaborn's specific barplot() method to show Stars by Style.
sns.barplot(data=Ramen_Rating_df, x="Style", y="Stars", color="skyblue")
# Adding title , Xlabel, ylabel
plt.title("Stars by Ramen Style")
plt.xlabel("Style")
plt.ylabel("Stars")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Step 3: Use Seaborn's generic catplot() method with kind="bar".
#Catplot function is used to create visualisations for categorical data
sns.catplot(data=Ramen_Rating_df, x="Style", y="Stars", kind="bar", color="skyblue")
plt.title("Stars by Ramen Style")
plt.xlabel("Style")
plt.ylabel("Stars")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Step 4: Modify the generic plot with a custom title and x-axis label.
sns.catplot(data=Ramen_Rating_df, x="Style", y="Stars", kind="bar", color="skyblue")
plt.title("Average Ramen Rating for Each Style")
plt.xlabel("Type of Ramen")
plt.ylabel("Average Stars")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Step 5: Keep only Japan, India, Taiwan and US, then plot each country
# in a separate subplot. col_wrap=2 places two subplots in each row.
selected_countries = Ramen_Rating_df.query('Country in ["Japan", "India", "Taiwan", "USA", "United States"]')

country_plot = sns.catplot(
    data=selected_countries,
    x="Style",
    y="Stars",
    kind="bar",
    col="Country",
    col_wrap=2,
    color="skyblue"
)
country_plot.set_xticklabels(rotation=45)
plt.tight_layout()
plt.show()

# Step 6: Give each subplot a custom title using its Country name.
country_plot = sns.catplot(
    data=selected_countries,
    x="Style",
    y="Stars",
    kind="bar",
    col="Country",
    col_wrap=2,
    color="skyblue"
)
country_plot.set_titles("Country: {col_name}")
country_plot.set_xticklabels(rotation=45)
country_plot.set_axis_labels("Ramen Style", "Average Stars")
plt.tight_layout()
plt.show()
