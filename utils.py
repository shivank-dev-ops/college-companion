import pandas as pd 

def load_csv(filename):
    try:
        return pd.read_csv(filename)
    except:
        return pd.DataFrame()
def save_csv(df, filename):
    df.to_csv(filename, index=False)