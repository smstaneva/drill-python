import pandas as pd

## Input
gapminder = pd.read_csv("user-novice-example-files-main/data/gapminder_data.csv")            

## Methods
gapminder.head(6)             # check if the object has the right type of data in it
gapminder.describe()          # generate descriptive statistics

# How many distinct years are available in gapminder?
len(gapminder["year"].unique())             # count the number of unique years (rows)

## DataFrame
df = pd.DataFrame(gapminder["year"].unique(), columns=["year"])             # # What are the disctinct years?; for more than 1 column, add column headers; 
df["interval"] = df["year"].diff().astype("Int64")        # What is the interval between the distinct years?; convert column <interval> to integer; Int64 can hold missing values, int64 not 
df
df.dtypes                                   # show data types of columns

##Series
df = pd.Series(gapminder["year"].unique())  # for 1 column

df.dtypes