import json
import os

notebook_path = r"f:\TRAE\Trae_international\projects_2026\05\linshi\Group_46.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

for i, cell in enumerate(nb['cells']):
    cell_id = cell.get('id', '')
    source = ''.join(cell.get('source', []))
    
    # Edit 1: Step 1 install - remove Tushare
    if cell_id == '24051e0d' and cell['cell_type'] == 'code':
        cell['source'] = ["%pip install numpy pandas matplotlib seaborn scipy statsmodels mplfinance tables\n"]
        print(f"Modified cell {i} (id={cell_id}): Step 1 install")
    
    # Edit 2: Step 1 import - remove tushare and datetime imports
    if cell_id == '43f66c7d' and cell['cell_type'] == 'code':
        cell['source'] = [
            "import pandas as pd\n",
            "import matplotlib.pyplot as plt\n",
            "import numpy as np\n",
            "import os\n",
            "import seaborn as sns\n",
            "import statsmodels.api as sm\n",
            "from scipy import stats\n",
            "import glob\n",
            "import datetime"
        ]
        print(f"Modified cell {i} (id={cell_id}): Step 1 import")
    
    # Edit 3: Step 2 - Replace Tushare data loading with akshare CSV reading
    if cell_id == 'a0498b3e' and cell['cell_type'] == 'code':
        cell['source'] = [
            "akshare_dir = r'f:\\TRAE\\Trae_international\\projects_2026\\05\\linshi'\n",
            "\n",
            "akshare_files = {\n",
            "    'BABA': 'BABA_akshare.csv',\n",
            "    'BIDU': 'BIDU_akshare.csv',\n",
            "    'JD': 'JD_akshare.csv',\n",
            "    'NTES': 'NTES_akshare.csv',\n",
            "    'TCOM': 'TCOM_akshare.csv',\n",
            "    'YUMC': 'YUMC_akshare.csv'\n",
            "}\n",
            "\n",
            "stock_names = {\n",
            "    'BABA': 'Alibaba Group',\n",
            "    'BIDU': 'Baidu Inc',\n",
            "    'JD': 'JD.com Inc',\n",
            "    'NTES': 'NetEase Inc',\n",
            "    'TCOM': 'Trip.com Group',\n",
            "    'YUMC': 'Yum China Holdings'\n",
            "}\n",
            "\n",
            "symbols = list(akshare_files.keys())\n",
            "\n",
            "all_data = pd.DataFrame()\n",
            "for ticker, filename in akshare_files.items():\n",
            "    file_path = os.path.join(akshare_dir, filename)\n",
            "    df = pd.read_csv(file_path)\n",
            "    df['ts_code'] = ticker\n",
            "    df['trade_date'] = pd.to_datetime(df['date']).dt.strftime('%Y%m%d')\n",
            "    df = df.rename(columns={\n",
            "        'open': 'open',\n",
            "        'high': 'high',\n",
            "        'low': 'low',\n",
            "        'close': 'close',\n",
            "        'volume': 'vol'\n",
            "    })\n",
            "    df['pre_close'] = df['close'].shift(1)\n",
            "    df['change'] = df['close'] - df['pre_close']\n",
            "    df['pct_chg'] = (df['change'] / df['pre_close'] * 100).round(2)\n",
            "    df['amount'] = df['vol']\n",
            "    all_data = pd.concat([all_data, df[['ts_code', 'trade_date', 'open', 'high', 'low', 'close', 'pre_close', 'change', 'pct_chg', 'vol', 'amount']]], ignore_index=True)\n",
            "\n",
            "print(f'Total rows: {len(all_data)}')\n",
            "print(all_data.head())\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Modified cell {i} (id={cell_id}): Step 2 data loading")
    
    # Edit 4: Step 7 - Replace CSMAR data loading with Wharton CSV reading
    if cell_id == '814511fd' and cell['cell_type'] == 'code':
        cell['source'] = [
            "wharton_file = r'f:\\TRAE\\Trae_international\\projects_2026\\05\\linshi\\jtwcpeumpjtmbpf6.csv'\n",
            "\n",
            "df_wharton = pd.read_csv(wharton_file)\n",
            "\n",
            "df_wharton['date'] = pd.to_datetime(df_wharton['date'], unit='s').dt.strftime('%Y-%m-%d')\n",
            "df_wharton = df_wharton[df_wharton['PRC'].abs() > 0]\n",
            "\n",
            "print(df_wharton['TICKER'].unique())\n",
            "\n",
            "stock_names_wharton = {\n",
            "    'BABA': 'Alibaba Group',\n",
            "    'BIDU': 'Baidu Inc',\n",
            "    'JD': 'JD.com Inc',\n",
            "    'NTES': 'NetEase Inc',\n",
            "    'TCOM': 'Trip.com Group',\n",
            "    'YUMC': 'Yum China Holdings'\n",
            "}\n",
            "\n",
            "df_wharton['date'] = pd.to_datetime(df_wharton['date'])\n",
            "\n",
            "df_pivot = df_wharton.pivot_table(index='date', columns='TICKER', values='PRC')\n",
            "df_pivot = df_pivot.rename(columns=stock_names_wharton)\n",
            "\n",
            "print(df_pivot.head())\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Modified cell {i} (id={cell_id}): Step 7 Wharton data loading")
    
    # Edit 5: Step 8 (CSMAR missing values) - update df to df_wharton
    if cell_id == '856fd750' and cell['cell_type'] == 'code':
        cell['source'] = [
            "print(df_wharton[['TICKER', 'PRC']].isnull().sum())\n",
            "\n",
            "import seaborn as sns\n",
            "sns.heatmap(df_wharton[['TICKER', 'PRC']].isnull(), cbar=False, cmap='viridis')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Modified cell {i} (id={cell_id}): Step 8 missing values")
    
    # Edit 6: Step 9 (CSMAR boxplot) - update df to df_wharton
    if cell_id == '983ad679' and cell['cell_type'] == 'code':
        cell['source'] = [
            "plt.figure(figsize=(10, 6))\n",
            "df_wharton.boxplot(\n",
            "    column='PRC',\n",
            "    by='TICKER',\n",
            "    grid=True\n",
            ")\n",
            "plt.title('Boxplot of Closing Prices (Wharton) by Stock')\n",
            "plt.suptitle('')\n",
            "plt.ylabel('Price')\n",
            "plt.show()\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Modified cell {i} (id={cell_id}): Step 9 boxplot")
    
    # Also check by source content for cells that don't have unique IDs
    if cell['cell_type'] == 'code':
        src = source
        
        # Step 9 Z-score for Wharton
        if 'Clsprc' in src and 'zscore' in src.lower() and 'outlier' in src.lower():
            cell['source'] = [
                "z_scores_wharton = df_wharton.groupby('TICKER')['PRC'].transform(\n",
                "    lambda x: np.abs(stats.zscore(x, nan_policy='omit'))\n",
                ")\n",
                "outlier_counts_wharton = df_wharton.groupby('TICKER').apply(\n",
                "    lambda g: (g['PRC'].notna() & (z_scores_wharton[g.index] > 3)).sum(), include_groups=False\n",
                ")\n",
                "print(outlier_counts_wharton)\n"
            ]
            cell['outputs'] = []
            cell['execution_count'] = None
            print(f"Modified cell {i}: Step 9 Wharton Z-score outliers")
        
        # Step 10 (CSMAR data type check)
        if 'df.dtypes' in src and 'Clsprc' not in src and 'Stkcd' not in src and 'df_wharton' not in src:
            pass  # skip, handled by specific id
        
        # Step 11 (CSMAR statistics) - look for Clsprc
        if 'Clsprc' in src and 'describe()' in src:
            cell['source'] = [
                "print(df_wharton.dtypes)\n",
                "\n",
                "df_wharton_pivot = df_wharton.pivot_table(index='date', columns='TICKER', values='PRC')\n",
                "df_wharton_pivot = df_wharton_pivot.rename(columns=stock_names_wharton)\n",
                "\n",
                "for column in df_wharton_pivot.columns:\n",
                "    print(f\"Wharton Statistics for {column}:\")\n",
                "    print(df_wharton_pivot[column].describe())\n",
                "    print(\"\\n\")\n",
                "\n",
                "fig, axes = plt.subplots(2, 3, figsize=(15, 8))\n",
                "axes = axes.flatten()\n",
                "for i, stock in enumerate(stock_names_wharton.values()):\n",
                "    if stock in df_wharton_pivot.columns:\n",
                "        ax = axes[i]\n",
                "        df_wharton_pivot[stock].plot(ax=ax, title=f'{stock} Price (Wharton)')\n",
                "        ax.set_xlabel('Date')\n",
                "        ax.set_ylabel('Close Price')\n",
                "\n",
                "plt.tight_layout()\n",
                "plt.show()\n"
            ]
            cell['outputs'] = []
            cell['execution_count'] = None
            print(f"Modified cell {i}: Step 11 Wharton statistics")
    
    # Update Step 6 candlestick chart for akshare data
    if 'mplfinance' in source and 'mpf.plot' in source and 'stock_code' in source:
        cell['source'] = [
            "import mplfinance as mpf\n",
            "\n",
            "import warnings\n",
            "warnings.filterwarnings('ignore')\n",
            "\n",
            "for stock_code in symbols:\n",
            "    stock_name = stock_names[stock_code]\n",
            "    df_candle = all_data[all_data['ts_code'] == stock_code].copy()\n",
            "    df_candle['trade_date'] = pd.to_datetime(df_candle['trade_date'], format='%Y%m%d')\n",
            "    df_candle = df_candle.sort_values('trade_date')\n",
            "    df_candle.set_index('trade_date', inplace=True)\n",
            "    df_candle = df_candle[['open', 'high', 'low', 'close', 'vol']].rename(columns={'vol': 'volume'})\n",
            "    mpf.plot(\n",
            "        df_candle,\n",
            "        type='candle',\n",
            "        volume=True,\n",
            "        title=f'{stock_name} ({stock_code}) - Candlestick',\n",
            "        style='yahoo',\n",
            "        mav=(5, 10, 20),\n",
            "        ylabel='Price',\n",
            "        ylabel_lower='Volume'\n",
            "    )\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Modified cell {i}: Step 6 candlestick chart")
    
    # Update Step 10 (Wharton data type and duplicate check)
    if cell_id == '675523d6' and cell['cell_type'] == 'code':
        cell['source'] = [
            "print(df_wharton.dtypes)\n",
            "\n",
            "df_wharton = df_wharton[~df_wharton.duplicated(subset=['TICKER', 'date'], keep='first')]\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Modified cell {i} (id={cell_id}): Step 10 data type and duplicates")

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

print("Done! Notebook modified successfully.")
