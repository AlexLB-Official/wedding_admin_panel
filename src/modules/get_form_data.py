# We import pandas for retrive the data from Google Drive Calc Sheets
import pandas as pd

def load_data():
    # Google Sheet id
    sheet_id = "1TXhTPVasiSL6z1gh60tqCwhtpCXKNTm452ADrsD_DFw"

    # We create the URL to download the file
    url_export = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv"

    # Now we try to read the csv file and in case of an exception we indicated with a message in the console
    try:
        # We use read_csv from pandas
        return pd.read_csv(url_export)
    except Exception as e:
        print(f"Error al intentar obtener los datos.\nError: {e}")
        return pd.DataFrame()



