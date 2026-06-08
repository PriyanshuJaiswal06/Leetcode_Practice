import pandas as pd

def big_countries(world: pd.DataFrame) -> pd.DataFrame:
    df = pd.DataFrame(world)
    df = df.loc[lambda x : (x["population"] >= 25000000) | (x["area"] >= 3000000)][["name","population", "area"]]
    return df