"""In this problem, we have to remove the rows with no elements or None in a specific column.
And for that we are going to use the 'dropna()' function, where we are going to specify the column we have to search for
the None value. 
We can select the column using the subset funtion. """
import pandas as pd

def dropMissingData(students: pd.DataFrame) -> pd.DataFrame:
    df = pd.DataFrame(students)
    return df.dropna(subset = ["name"])