import pandas as pd

def find_products(products: pd.DataFrame) -> pd.DataFrame:
    df = pd.DataFrame(products)
    return  df.loc[lambda x: (x["low_fats"] == "Y") & (x["recyclable"] == "Y")][["product_id"]]