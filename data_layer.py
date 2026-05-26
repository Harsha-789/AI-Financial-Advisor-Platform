
import pandas as pd


CLIENT_DATA_PATH = "data/clients.csv"


def load_clients():

    df = pd.read_csv(CLIENT_DATA_PATH)

    return df


def save_clients(df):

    df.to_csv(
        CLIENT_DATA_PATH,
        index=False
    )