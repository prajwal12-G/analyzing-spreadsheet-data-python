def dataset_info(df):
    print(df.head())
    print(df.info())
    print(df.describe())

def filter_seaplanes(df):
    return df[df["Airline"] == "Seaplane"]

def statistics(df):

    print("Mean Passengers:",
          df["Passengers"].mean())

    print("Median Passengers:",
          df["Passengers"].median())

    print("Maximum Passengers:",
          df["Passengers"].max())

    print("Minimum Passengers:",
          df["Passengers"].min())