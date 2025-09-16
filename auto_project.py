# This is a data cleaning application   
"""
Please create a python application that can take datasets and clean the data
    - It should ask for datasets path and name
    - it should check number of duplicats and remove all the duplicates 
    - it should keep a copy of all the duplicates
    - it should check for missing values 
    - if any column that is numeric it should replace nulls with mean else it should drop that rows
    - at end it should save the data as clean data and also return 
    - duplicates records, clean_data 
"""

import pandas as pd
import numpy as np
import time
import openpyxl
import xlrd
import os
import random

# data_path = 'day16_walmart.xlsx' 
# data_name = 'walmart'

def data_cleaning_agent(data_path, data_name):

    print("\nIt take few seconds to Analyse file")
    sec = random.randint(1,4)
   
        # Check if data path exists

    if not os.path.exists(data_path):
        print("Please enter correct Path !  Try again..")
        return
    else:
        # check the filetype
        print("Thank you for give me Correct Details")

        if data_path.endswith('.csv'):
            print("Dataset is CSV  !")
            data = pd.read_csv(data_path, encoding_errors= 'ignore')

        elif data_path.endswith('.xlsx'):
            print("Dataset is excel file  !")
            data = pd.read_excel(data_path)

        else: 
            print("Unknow file type")
            return

        # showing number of records
    print(f"\nDataset contain total rows: {data.shape[0]} \n Total Columns: {data.shape[1]}")

    # Start Cleaning

    dupli = data.duplicated()
    total_duplicate = data.duplicated().sum()

    print(f"\nPlease wait for {sec}seconds! checking duplicates...")
    time.sleep(sec)

    print(f"Datasets has total duplicates records : {total_duplicate}")

    if total_duplicate > 0:
        duplicate_records = data[dupli]
        duplicate_records.to_csv(f'{data_name}_duplicate.csv', index=None)

    # delecting Duplicates
    df = data.drop_duplicates().copy()


    # Find missing values
    total_mis_value = df.isnull().sum().sum()
    mis_value_columns = df.isnull().sum()

    print(f"\nPlease wait for {sec}seconds! checking missing values...")
    time.sleep(sec)

    print(f"Dataset has Total missing value: {total_mis_value}")
    print(f"Dataset contain missing value by columns \n {mis_value_columns}")


    # dealing with missing values
        # fillna mean value-- int and float
        # dropna -- any object

    columns = df.columns

    for col in columns:
        if df[col].dtype in (float, int):
            df[col] = df[col].fillna(df[col].mean())

        else:
            df.dropna(subset = [col], inplace=True)

    print(f"\n\nCongrats! Dataset is cleaned!\n Number of Rows: {df.shape[0]}\n Number of Columns: {df.shape[1]}")

        #save the cleaned dataset
    df.to_csv(f'{data_name}_Clean_data.csv', index=None)
    print("Dataset is Saved!")


if __name__ == "__main__":

    # ask path and file name
    data_path = input("Please enter dataset Path: ")
    data_name = input("Please enter dataset Name: ")

    data_cleaning_agent(data_path, data_name)
 








