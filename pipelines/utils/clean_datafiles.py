""" FILE INFO
clean_datafiles.py is a utilities file for the data-cleaning processes needed
when importing the raw data from the boardgamegeek API into my database
1. raw data coming from an XML-based API (I think)
2. data needs to be cleaned and small annoying things removed - working at the .csv level here
3. another file needs to hold utils for integration of data into the dataframes
"""

from typing import Any
import pandas as pd
import html
import ftfy
import re

def drop_columns (filepath, input_data: pd.DataFrame) -> pd.DataFrame:
    """
    TODO: Drop the columns we know we don't need from raw BGG data

    Args:
        input_data - pd.DF - from BGG API
        filepath?

    Returns:
        the same DF but with columns dropped
    """

    # Drop unnecessary columns
    drop_columns = ["field1", "suggested_num_players", "suggested_playerage",
                    "suggested_language_dependence", "Strategy Game Rank", "Family Game Rank"]
    df = df.drop(columns=drop_columns, errors='ignore')

    return df


def clean_column(clm):
    """ HELPER FUNCTION TO CLEAN COLUMNS
    TODO: intake any column and clean up by unescaping HTML entities,
    TODO: and removing stray tags and extra spaces, trim whitepspace

    Args:
        input_data: the column to be cleaned (run this inside a df

    Returns:
        the column, cleaned
    """

    #This is an old statement, but can we set column to utf-8 encoding?
    df = pd.read_csv(FILE_TO_CLEAN, encoding='utf-8')

    #fix text encoding issues
    cleaned = ftfy.fix_text(clm)
    # Unescape HTML entities (e.g., &amp; -> &)
    cleaned = html.unescape(cleaned)
    # Remove any stray HTML tags (if any)
    cleaned = re.sub(r'<[^>]+>', '', cleaned)
    # Replace multiple spaces with a single space
    cleaned = re.sub(r'\s+', ' ', cleaned)
    #Remove "&#10;" and other HTML artifacts
    cleaned = cleaned.astype(str).apply(lambda x: re.sub(r'&#\d+;', ' ', x))
    cleaned = cleaned.str.strip()


    # Trim whitespace
    return cleaned.strip()



def replace_blanks (column, input_data: pd.DataFrame) -> pd.DataFrame:
    """
    TODO: work th and update empty fields to "Unknown" or other placeholder in key fields

    Args:
        input_data (pd.DataFrame): incoming data from BGG (converted from .csv)
        column name

    Returns:
        pd.DataFrame  updated with blanks removed
    """

    # Fill missing `COLUMN` with "Unknown" (temporary solution)
    df[column].fillna("Unknown", inplace=True)

    # Save cleaned dataset (optional)
    df[column] = df[column].fillna("Unknown")

    return df



def fix_pubyear (column, input_data: pd.DataFrame) -> pd.DataFrame:
    """
    TODO: make sure publication year column is a number not text and not blank

    Args:
        input_data (pd.DataFrame): incoming data from BGG (converted from .csv)
        column name

    Returns:
        pd.DataFrame  updated with blanks removed
    """

    # Ensure output directory exists
    os.makedirs("../data/processed", exist_ok=True)

    # Load your existing parquet
    df = pd.read_parquet("/data/processed/gamedata.parquet")

    # Coerce to numeric, replace invalid or negative years with 0
    df["yearpublished"] = pd.to_numeric(df["yearpublished"], errors="coerce").fillna(0).astype(int)
    df.loc[df["yearpublished"] < 1900, "yearpublished"] = 0  # Custom rule

    # Save back to parquet, overwriting the old file
    df.to_parquet(".../data/processed/gamedata.parquet", index=False)
    print("✅ yearpublished cleaned and parquet file updated!")

    # Verify the changes and print to console

    return df




def remove_games(input_data: pd.DataFrame) -> pd.DataFrame:
    """
    TODO: drop game data for low-value entires without key data like mechanis

    Args:
        input_data (pd.DataFrame): incoming data from BGG (converted from .csv)

    Returns:
        pd.DataFrame  updated with ganes removed
    """


    # --- Drop games with no mechanics ---
    df = df.dropna(subset=['boardgamemechanic'])

    # --- Convert string lists to actual Python lists ---
    def convert_to_list(value):
        try:
            return ast.literal_eval(value) if isinstance(value, str) and value.startswith("[") else []
        except (SyntaxError, ValueError):
            return []  # If parsing fails, return an empty list

    df['boardgamecategory'] = df['boardgamecategory'].apply(convert_to_list)
    df['boardgamemechanic'] = df['boardgamemechanic'].apply(convert_to_list)