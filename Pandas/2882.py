"""In this problem, we have to remove the duplicate rows from the data, and only keep the first occurance of the data.
And for that, we are going to use 'drop_duplicates() functions, which is use to remove duplicates from a  dataframe.
We have to then mention the column we are going to search for duplicates. """
import pandas as pd

def dropDuplicateEmails(customers: pd.DataFrame) -> pd.DataFrame:
    df = pd.DataFrame(customers)
    return df.drop_duplicates(subset=["email"])