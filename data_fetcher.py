import yfinance as yf
import pandas as pd
import pytz
from datetime import datetime, timedelta

def get_clean_data(ticker, target_date_str):
    """Mengambil data 40 hari ke belakang, convert timezone, dan flatten index."""
    try:
        end_dt = datetime.strptime(target_date_str, '%Y-%m-%d') + timedelta(days=1)
        start_dt = end_dt - timedelta(days=50) # Buffer cukup untuk MA20 & rata-rata volume

        df = yf.download(f"{ticker}.JK", start=start_dt.strftime('%Y-%m-%d'), 
                         end=end_dt.strftime('%Y-%m-%d'), progress=False)

        if df.empty or len(df) < 25:
            return None

        # Konversi Timezone ke Jakarta
        if df.index.tz is None:
            df.index = df.index.tz_localize('UTC').tz_convert('Asia/Jakarta')
        else:
            df.index = df.index.tz_convert('Asia/Jakarta')

        # Flatten Multi-index (yfinance fix)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        # Pastikan data terurut dan hanya sampai tanggal target
        df = df[df.index <= target_date_str].sort_index()
        
        return df
    except Exception as e:
        print(f"Error fetching {ticker}: {e}")
        return None