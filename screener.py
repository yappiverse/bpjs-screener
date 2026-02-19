import pandas as pd
import os

# --- KONFIGURASI SCREENER ---
# Masukkan nama file hasil analisa kamu di sini
INPUT_FILE = "Hasil_Analisa_2026-02-19.xlsx" 

# Pilih metriks boolean mana saja yang HARUS bernilai True
# Jika ingin sangat ketat (High Conviction), masukkan semua metriks kunci
CRITERIA_COLUMNS = [
    'B_D0_Volume_Spike',
    'B_Volume_Flow_Up',
    'B_Strong_Finish',
    'B_New_20D_High',      # Ini filter paling berat (breakout)
    'B_Price_Above_MA20',  # Memastikan bukan sekadar technical rebound di downtrend
    'B_D0_Open_Not_Low'    # Indikasi power sejak market buka
]

def run_screener():
    if not os.path.exists(INPUT_FILE):
        print(f"❌ File {INPUT_FILE} tidak ditemukan!")
        return

    # 1. Load Data
    df = pd.read_excel(INPUT_FILE)
    total_awal = len(df)

    # 2. Proses Filtering (Must match ALL criteria)
    # Kita menggunakan reduce untuk memastikan semua kolom di CRITERIA_COLUMNS bernilai True
    screened_df = df.copy()
    for col in CRITERIA_COLUMNS:
        if col in screened_df.columns:
            screened_df = screened_df[screened_df[col] == True]
        else:
            print(f"⚠️ Warning: Kolom {col} tidak ditemukan di Excel.")

    # 3. Output Hasil
    print("\n" + "="*50)
    print("🎯 HASIL SCREENING (STRICT MODE)")
    print("="*50)
    print(f"Total Saham Awal  : {total_awal}")
    print(f"Total Lolos Screen: {len(screened_df)}")
    print("-" * 50)

    if not screened_df.empty:
        # Tampilkan kolom-kolom penting saja di terminal
        display_cols = ['emiten', 'price_open', 'max_gain_today', 'raw_vol_ratio', 'raw_close_pos']
        print(screened_df[display_cols].to_string(index=False))
        
        # 4. Simpan ke Excel Baru
        output_name = f"Top_Picks_{INPUT_FILE}"
        screened_df.to_excel(output_name, index=False)
        print(f"\n✅ Daftar saham pilihan disimpan di: {output_name}")
    else:
        print("😭 Tidak ada saham yang memenuhi SEMUA kriteria.")
        print("Saran: Kurangi beberapa kriteria di 'CRITERIA_COLUMNS' jika terlalu ketat.")

if __name__ == "__main__":
    run_screener()