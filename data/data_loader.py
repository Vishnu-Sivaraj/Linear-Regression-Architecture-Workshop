import pandas as pd
from utils.sql_runner import run_sql

def load_data():
    query = """
    SELECT TIMESTAMP, FEED_ID, READING
    FROM CATDC_DATA_FEED
    ORDER BY TIMESTAMP ASC
    """
    rows = run_sql(query)
    df_raw = pd.DataFrame(rows, columns=["Time", "Axis", "Reading"])
    df_raw['Time'] = pd.to_datetime(df_raw['Time'])

    df = df_raw.pivot_table(index='Time', columns='Axis', values='Reading', aggfunc='mean').reset_index()
    df.columns = ['Time'] + [f'Axis{int(col)}' for col in df.columns[1:]]
    df['Elapsed'] = (df['Time'] - df['Time'].iloc[0]).dt.total_seconds()
    return df