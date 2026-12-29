from os import name

from configs import DATA_PATH, CLEANED_DATA_PATH
import pandas as pd
"""
# Loading the dataset
df = pd.read_csv(DATA_PATH)
print("Dataset loaded successfully!")
"""
# loading the dataset
def load_data(path):
        return pd.read_csv(path)

df = load_data(DATA_PATH)
print("Dataset loaded successfully!")

# check the dataset
def check_dataset(df):
    print("Dataset shape:", df.shape)

    print("Dataset columns:", df.columns)

    print("Dataset info:", df.info())

    print("Dataset description:", df.describe())

    print("Dataset head:", df.head())

    print("Number of missing values in each columns:", df.isna().sum())

check_dataset(df)
print("Dataset checked successfully!")

# modifying the dataset
def modify_dataset(df):
    # lowercase and removing the spaces from the columns
    df.columns = df.columns.str.lower().str.replace(' ', '_')

    # renamin the columns for better understanding
    df = df.rename(columns={
         'name': 'restaurant_name',
         'approx_cost(for_two_people)': 'cost_for_two_people',
         'listed_in(type)': 'listed_in_type'
         }, errors='raise')
    return df

df = modify_dataset(df)
print(df.head())                        # to check the results of the modifications
print(df.columns)                       # columns after modifications
print("Dataset modified successfully!")

# convert the rate column to a float by removing denominator characters
def handleRate(value):
    value=str(value).split('/')
    value=value[0];
    return float(value)

df['rate']=df['rate'].apply(handleRate)
print(df.head())

# check for missing values in the dataset
def check_missing_values(df):
    missing_values = df.isnull().sum()
    missing_values = missing_values[missing_values > 0]
    missing_values = missing_values.sort_values()
    print("Missing values in the dataset:", missing_values.sum())

check_missing_values(df)
print("Missing values checked successfully!")

# sorting the dataset based on a specific criteria
def sort_dataset(df):
     df = df.sort_values(by='rate', ascending=False)
     return df

df = sort_dataset(df)
print(df.head())                        # to check the results of the sorting
print("Dataset sorted successfully!")

# save the cleaned dataset to a new CSV file
def save_cleaned_data(df, path):
    df = df.to_csv(path, index=False)
    return df

df = save_cleaned_data(df, CLEANED_DATA_PATH)
print("Cleaned dataset saved successfully!")
