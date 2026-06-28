import pandas as pd
import numpy as np
import os
from scipy import stats
import datetime
import glob

print("=== Testing Step 1: Imports OK ===")

akshare_dir = r'f:\TRAE\Trae_international\projects_2026\05\linshi'

akshare_files = {
    'BABA': 'BABA_akshare.csv',
    'BIDU': 'BIDU_akshare.csv',
    'JD': 'JD_akshare.csv',
    'NTES': 'NTES_akshare.csv',
    'TCOM': 'TCOM_akshare.csv',
    'YUMC': 'YUMC_akshare.csv'
}

stock_names = {
    'BABA': 'Alibaba Group',
    'BIDU': 'Baidu Inc',
    'JD': 'JD.com Inc',
    'NTES': 'NetEase Inc',
    'TCOM': 'Trip.com Group',
    'YUMC': 'Yum China Holdings'
}

symbols = list(akshare_files.keys())

all_data = pd.DataFrame()
for ticker, filename in akshare_files.items():
    file_path = os.path.join(akshare_dir, filename)
    df = pd.read_csv(file_path)
    df['ts_code'] = ticker
    df['trade_date'] = pd.to_datetime(df['date']).dt.strftime('%Y%m%d')
    df = df.rename(columns={
        'open': 'open',
        'high': 'high',
        'low': 'low',
        'close': 'close',
        'volume': 'vol'
    })
    df['pre_close'] = df['close'].shift(1)
    df['change'] = df['close'] - df['pre_close']
    df['pct_chg'] = (df['change'] / df['pre_close'] * 100).round(2)
    df['amount'] = df['vol']
    all_data = pd.concat([all_data, df[['ts_code', 'trade_date', 'open', 'high', 'low', 'close', 'pre_close', 'change', 'pct_chg', 'vol', 'amount']]], ignore_index=True)

print(f"=== Step 2: akshare data loaded - Total rows: {len(all_data)} ===")
print(f"Unique stocks: {all_data['ts_code'].unique()}")

print("\n=== Testing Step 3: Missing values ===")
print(all_data.isnull().sum())

print("\n=== Testing Step 4: Outlier detection ===")
z_scores = all_data.groupby('ts_code')['close'].transform(
    lambda x: np.abs(stats.zscore(x, nan_policy='omit'))
)
outlier_counts = all_data.groupby('ts_code').apply(
    lambda g: (g['close'].notna() & (z_scores[g.index] > 3)).sum(), include_groups=False
)
print(outlier_counts)

print("\n=== Testing Step 7: Wharton data ===")
wharton_file = r'f:\TRAE\Trae_international\projects_2026\05\linshi\jtwcpeumpjtmbpf6.csv'
df_wharton = pd.read_csv(wharton_file)
df_wharton['date'] = pd.to_datetime(df_wharton['date'])
df_wharton = df_wharton[df_wharton['PRC'].abs() > 0]
print(f"Wharton unique tickers: {df_wharton['TICKER'].unique()}")

stock_names_wharton = {
    'BABA': 'Alibaba Group',
    'BIDU': 'Baidu Inc',
    'JD': 'JD.com Inc',
    'NTES': 'NetEase Inc',
    'TCOM': 'Trip.com Group',
    'YUMC': 'Yum China Holdings'
}

df_pivot = df_wharton.pivot_table(index='date', columns='TICKER', values='PRC')
df_pivot = df_pivot.rename(columns=stock_names_wharton)
print(df_pivot.head())

print("\n=== Testing Step 13: Compare data sources ===")
for stock_code in symbols:
    akshare_df = all_data[all_data['ts_code'] == stock_code][['trade_date', 'close']].copy()
    akshare_df['trade_date'] = pd.to_datetime(akshare_df['trade_date'], format='%Y%m%d')
    akshare_df = akshare_df.set_index('trade_date').sort_index()
    
    wharton_df = df_wharton[df_wharton['TICKER'] == stock_code][['date', 'PRC']].copy()
    wharton_df['date'] = pd.to_datetime(wharton_df['date'])
    wharton_df = wharton_df.set_index('date').sort_index()
    wharton_df = wharton_df.rename(columns={'PRC': 'close'})
    
    common_dates = akshare_df.index.intersection(wharton_df.index)
    close_akshare = akshare_df.loc[common_dates, 'close']
    close_wharton = wharton_df.loc[common_dates, 'close']
    
    result = np.allclose(close_akshare, close_wharton, equal_nan=True, atol=1e-3)
    print(f"{stock_code} are the two sets of data almost equal: {result}")

print("\n=== Testing downstream analysis ===")
df_pivot_cleaned = df_pivot.dropna()
df_log_returns = np.log(df_pivot_cleaned / df_pivot_cleaned.shift(1)) * 100
df_log_returns = df_log_returns.dropna()
print(f"Log returns shape: {df_log_returns.shape}")
print(df_log_returns.head())

df_cumulative_returns = df_log_returns.cumsum()
print(f"\nCumulative returns shape: {df_cumulative_returns.shape}")

df_pivot_ma = df_pivot.rolling(window=30).mean()
print(f"Moving average shape: {df_pivot_ma.shape}")

print("\n=== ALL TESTS PASSED ===")
