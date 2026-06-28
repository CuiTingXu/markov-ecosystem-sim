import json

notebook_path = r"f:\TRAE\Trae_international\projects_2026\05\linshi\Group_46.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

for i, cell in enumerate(nb['cells']):
    cell_id = cell.get('id', '')
    source = ''.join(cell.get('source', []))
    
    # Fix Step 10: Winsorize - update outlier_counts to outlier_counts_wharton
    if cell_id == '52759373' and cell['cell_type'] == 'code':
        cell['source'] = [
            "def winsorize(df, col, group_col, threshold=3, quantile=0.95):\n",
            "    groups = df[group_col].values\n",
            "    values = df[col].values\n",
            "\n",
            "    unique_groups = np.unique(groups)\n",
            "    group_quantiles = {\n",
            "        g: np.quantile(values[groups == g], quantile)\n",
            "        for g in unique_groups\n",
            "    }\n",
            "    quantiles = np.array([group_quantiles[g] for g in groups])\n",
            "\n",
            "    z_scores = np.zeros_like(values)\n",
            "    for g in unique_groups:\n",
            "        group_mask = groups == g\n",
            "        z_scores[group_mask] = np.abs(stats.zscore(values[group_mask]))\n",
            "\n",
            "    df[col] = np.where(z_scores > threshold, quantiles, values)\n",
            "    return df\n",
            "\n",
            "print(\"Number of outliers after processing:\\n\", outlier_counts_wharton)\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 10 winsorize")
    
    # Fix Step 11: Data type check for Wharton data
    if cell_id == 'c27f73fd' and cell['cell_type'] == 'code':
        cell['source'] = [
            "print(df_wharton.dtypes)\n",
            "\n",
            "df_wharton = df_wharton[~df_wharton.duplicated(subset=['TICKER', 'date'], keep='first')]\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 11 data types")
    
    # Fix Step 13: Compare two data sources (akshare vs Wharton)
    if cell_id == '43ba2f9c' and cell['cell_type'] == 'code':
        cell['source'] = [
            "# Compare all stocks between akshare (all_data) and Wharton (df_wharton)\n",
            "results = {}\n",
            "for stock_code in symbols:\n",
            "    akshare_df = all_data[all_data['ts_code'] == stock_code][['trade_date', 'close']].copy()\n",
            "    akshare_df['trade_date'] = pd.to_datetime(akshare_df['trade_date'], format='%Y%m%d')\n",
            "    akshare_df = akshare_df.set_index('trade_date').sort_index()\n",
            "    \n",
            "    wharton_df = df_wharton[df_wharton['TICKER'] == stock_code][['date', 'PRC']].copy()\n",
            "    wharton_df['date'] = pd.to_datetime(wharton_df['date'])\n",
            "    wharton_df = wharton_df.set_index('date').sort_index()\n",
            "    wharton_df = wharton_df.rename(columns={'PRC': 'close'})\n",
            "    \n",
            "    common_dates = akshare_df.index.intersection(wharton_df.index)\n",
            "    close_akshare = akshare_df.loc[common_dates, 'close']\n",
            "    close_wharton = wharton_df.loc[common_dates, 'close']\n",
            "    \n",
            "    result = np.allclose(close_akshare, close_wharton, equal_nan=True, atol=1e-3)\n",
            "    results[stock_code] = result\n",
            "    print(f\"{stock_code} Are the two sets of data almost equal (allclose, atol=1e-3): {result}\")\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 13 comparison")

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

print("Done! Additional fixes applied.")
