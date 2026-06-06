import pandas as pd

def fillMissingValues(products: pd.DataFrame) -> pd.DataFrame:
    df = pd.DataFrame(products)
    return df.fillna(0)
