import pandas as pd

file = 'customer_support_tickets.csv'

def main():
    df = pd.read_csv(file)
    print(df.head())
    print(df.shape)

main()
