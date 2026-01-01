import pandas as pd

def display_tips():
        df = pd.read_csv('tips.csv')

        print("--- Tips Record Summary ---")
        print(df.head())

        print("\n--- Statistics ---")
        print(df.describe())

if __name__ == "__main__":
    display_tips()

