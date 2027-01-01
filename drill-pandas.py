import pandas as pd

## Input
gapminder = pd.read_csv("user-novice-example-files-main/data/gapminder_data.csv")            

## Methods
gapminder.head(6)             # check if the object has the right type of data in it
gapminder.describe()          # generate descriptive statistics

# Purpose: Identify the extreme outlier countries with high GDP
# Method:  
# 1. Compute the first quartile (Q1) and third quartile (Q3)
# 2. Compute the interquartile range IQR = Q3 − Q1
# 3. Compute the upper_outer_fence = Q3 + 1.5 × IQR
# 4. Any observation exceeding upper_outer_fence shall be flagged as extreme outlier
gapminder["gdpPercap"].quantile(q=[0.25, 0.75])
IQR = Q3 - Q1
IQR
upper_outer_fence = Q3 + 3 * IQR
upper_outer_fence
extreme_outlier = gapminder[gapminder["gdpPercap"] > upper_outer_fence]
extreme_outlier

# calculate how many distinct years are available in gapminder
len(gapminder["year"].unique())             # count the number of unique years (rows)

## DataFrame
df = pd.DataFrame(gapminder["year"].unique(), columns=["year"])             # display the disctinct years; for more than 1 column, add column headers
df["interval"] = df["year"].diff().astype("Int64")        # calculate the interval between the distinct years; convert column <interval> to integer; Int64 can hold missing values, int64 not 
df
df.dtypes                                   # show data types of columns

##Series
df = pd.Series(gapminder["year"].unique())  # for 1 column
df.dtypes

import seaborn as sns

## Functions
sns.lineplot(
             data=gapminder,              # <data> is parameter, <gapminder> is argument
             x="year", 
             y="gdpPercap", 
             hue="continent",             # group by color within a column
             units="country",             # separate line for each unit
             palette="Pastel1",
             estimator=None,              # separate line for each unit
             linewidth=0.75               # reduce the overlap between the lines so the plot is easier to read; <linewidth> is from matplotlib library; in seaborn listed under kwargs
             )