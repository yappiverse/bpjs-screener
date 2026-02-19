import pandas as pd

def calculate_metrics(df, ticker, target_date_str):
    """Menghitung 15 metriks (Raw & Boolean) berdasarkan data OHLCV."""
    d0 = df.iloc[-1]
    d1 = df.iloc[-2]
    d2 = df.iloc[-3]
    
    # Pre-calculations untuk Average (5 & 20 hari)
    avg_vol_5 = df['Volume'].iloc[-6:-1].mean()
    avg_range_5 = (df['High'] - df['Low']).iloc[-6:-1].mean()
    ma5_today = df['Close'].iloc[-5:].mean()
    ma5_yesterday = df['Close'].iloc[-6:-1].mean()
    ma20_today = df['Close'].iloc[-20:].mean()
    max_20d_high = df['High'].iloc[-21:-1].max()

    # Perhitungan Raw Metrics
    price_open = d0['Open']
    max_gain_today = ((d0['High'] - d0['Open']) / d0['Open']) * 100
    raw_close_pos = ((d0['Close'] - d0['Low']) / (d0['High'] - d0['Low'])) * 100 if d0['High'] != d0['Low'] else 0
    raw_range_pct = ((d0['High'] - d0['Low']) / d0['Low']) * 100
    raw_gap_pct = ((d0['Open'] - d1['Close']) / d1['Close']) * 100
    raw_body_pct = (abs(d0['Close'] - d0['Open']) / (d0['High'] - d0['Low'])) * 100 if d0['High'] != d0['Low'] else 0

    # Dictionary Output
    data = {
        'emiten': ticker,
        'tanggal_today': target_date_str,
        'price_open': round(price_open, 2),
        'max_gain_today': round(max_gain_today, 2),
        'raw_vol_ratio': round(d0['Volume'] / avg_vol_5, 2),
        'raw_close_pos': round(raw_close_pos, 2),
        'raw_range_pct': round(raw_range_pct, 2),
        # Boolean Metrics
        'B_D0_Close_Near_High': raw_close_pos > 85,
        'B_D0_Open_Not_Low': d0['Open'] > d0['Low'],
        'B_D0_High_Volatility': raw_range_pct > 5,
        'B_D0_Volume_Spike': d0['Volume'] > (1.8 * avg_vol_5),
        'B_D1_Volume_OK': d1['Volume'] > avg_vol_5,
        'B_D1_High_Volatility': ((d1['High'] - d1['Low']) / d1['Low']) > 0.04,
        'B_D1_Positive': d1['Close'] > d1['Open'],
        'B_Volume_Flow_Up': d0['Volume'] > d1['Volume'],
        'B_Price_Above_MA5': d0['Close'] > ma5_today,
        'B_Price_Above_MA20': d0['Close'] > ma20_today,
        'B_MA5_Sloping_Up': ma5_today > ma5_yesterday,
        'B_Gap_Up': raw_gap_pct > 0.5,
        'B_Full_Body': raw_body_pct > 75,
        'B_High_Range': (d0['High'] - d0['Low']) > avg_range_5,
        'B_New_20D_High': d0['Close'] > max_20d_high,
        'B_Strong_Finish': d0['Close'] > d0['Open'] and raw_close_pos > 90
    }
    return data

def print_summary_stats(final_df):
    """Mencetak statistik frekuensi kemunculan metriks boolean."""
    print("\n" + "="*40)
    print(f"📊 STATISTIK METRIKS (N={len(final_df)})")
    print("="*40)
    bool_cols = [c for c in final_df.columns if c.startswith('B_')]
    for col in bool_cols:
        count = final_df[col].sum()
        pct = (count / len(final_df)) * 100
        print(f"{col.replace('B_', ''):<20}: {int(count)} saham ({pct:.1f}%)")