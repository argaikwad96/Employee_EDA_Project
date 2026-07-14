import pandas as pd


def dataset_info(df):
    print("\n========== First 5 Rows ==========")
    print(df.head())

    print("\n========== Last 5 Rows ==========")
    print(df.tail())

    print("\n========== Dataset Information ==========")
    print(df.info())

    print("\n========== Dataset Shape ==========")
    print(df.shape)

    print("\n========== Columns ==========")
    print(df.columns)

    print("\n========== Data Types ==========")
    print(df.dtypes)

    print("\n========== Statistical Summary ==========")
    print(df.describe())


def check_missing_values(df):
    print("\n========== Missing Values ==========")
    print(df.isnull().sum())


def check_duplicates(df):
    print("\n========== Duplicate Records ==========")
    print(df.duplicated().sum())


def remove_duplicates(df):
    df = df.drop_duplicates()
    return df


def save_clean_data(df):
    df.to_csv("data/employee_cleaned.csv", index=False)
    print("\nCleaned dataset saved successfully.")