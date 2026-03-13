import pandas as pd

def preprocess():

    data = pd.read_csv("dataset/produce.csv")

    print("Original Dataset Shape:", data.shape)

    data.columns = data.columns.str.strip()

    # Convert wide format → long format
    df = pd.melt(
        data,
        id_vars=["Particulars", "Frequency", "Unit"],
        var_name="Year",
        value_name="Production"
    )

    # Clean year column
    df["Year"] = df["Year"].str.replace("3-", "")
    df["Year"] = pd.to_numeric(df["Year"], errors="coerce")

    # Convert production to numeric
    df["Production"] = pd.to_numeric(df["Production"], errors="coerce")

    # Remove missing values
    df = df.dropna()

    print("Transformed Dataset Shape:", df.shape)

    return df


if __name__ == "__main__":

    df = preprocess()

    print("\nFirst 5 rows:\n")
    print(df.head())