# Get the Size of a DataFrame
import pandas as pd

def getDataframeSize(players: pd.DataFrame) -> list[int]:
    df =  pd.DataFrame(players)
    rows = df.shape[0]
    column = df.shape[1]
    return [rows, column]