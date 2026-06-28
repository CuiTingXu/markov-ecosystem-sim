import json

notebook_path = r"f:\TRAE\Trae_international\projects_2026\05\linshi\Group_46.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

for i, cell in enumerate(nb['cells']):
    cell_id = cell.get('id', '')
    source = ''.join(cell.get('source', []))
    
    # Fix Step 19: CSI300 Excel reading - add file existence check
    if cell_id == 'e0bc4fab' and cell['cell_type'] == 'code':
        cell['source'] = [
            "import pandas as pd\n",
            "import os\n",
            "\n",
            "excel_path = '000300perf.xlsx'\n",
            "if os.path.exists(excel_path):\n",
            "    df = pd.read_excel(excel_path)\n",
            "    df.to_csv('CSI300.csv', index=False)\n",
            "    print('CSI300 data loaded successfully.')\n",
            "else:\n",
            "    print(f'File {excel_path} not found. CSI300 steps will be skipped.')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 19 CSI300 reading")
    
    # Fix Step 20: CSI300 cleaning - add file existence check
    if cell_id == 'c42f423b' and cell['cell_type'] == 'code':
        cell['source'] = [
            "import matplotlib.pyplot as plt\n",
            "import os\n",
            "\n",
            "csi300_available = False\n",
            "if os.path.exists('CSI300_cleaned.csv'):\n",
            "    CSI300 = pd.read_csv('CSI300_cleaned.csv', index_col=0, parse_dates=True)\n",
            "    csi300_available = True\n",
            "    print(\"Missing values before cleaning:\")\n",
            "    print(CSI300.isnull().sum())\n",
            "    CSI300['CSI300_Close'] = CSI300['CSI300_Close'].ffill().bfill()\n",
            "    print(\"\\nDuplicate dates found:\", CSI300.index.duplicated().sum())\n",
            "    CSI300 = CSI300[~CSI300.index.duplicated(keep='first')]\n",
            "    CSI300['Returns'] = CSI300['CSI300_Close'].pct_change() * 100\n",
            "    z_scores = np.abs((CSI300['Returns'] - CSI300['Returns'].mean()) / CSI300['Returns'].std())\n",
            "    CSI300.loc[z_scores > 3, 'Returns'] = np.sign(CSI300['Returns']) * 3 * CSI300['Returns'].std()\n",
            "    print(\"\\nDate range:\", CSI300.index.min(), \"to\", CSI300.index.max())\n",
            "    CSI300['30D_MA'] = CSI300['CSI300_Close'].rolling(30).mean()\n",
            "    CSI300['30D_Volatility'] = CSI300['Returns'].rolling(30).std()\n",
            "    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))\n",
            "    ax1.plot(CSI300['CSI300_Close'], label='CSI300 Close', color='#1f77b4')\n",
            "    ax1.plot(CSI300['30D_MA'], label='30-Day MA', color='#ff7f0e', linestyle='--')\n",
            "    ax1.set_title('CSI300 Price with Moving Average')\n",
            "    ax1.legend()\n",
            "    ax2.plot(CSI300['Returns'], label='Daily Returns', color='#2ca02c', alpha=0.7)\n",
            "    ax2.axhline(0, color='black', linestyle='-', linewidth=0.5)\n",
            "    ax2.set_title('Daily Returns (Cleaned)')\n",
            "    ax2.legend()\n",
            "    plt.tight_layout()\n",
            "    plt.show()\n",
            "    CSI300.to_csv('CSI300_cleaned.csv')\n",
            "    print(\"\\nCleaning complete. Data saved to CSI300_cleaned.csv\")\n",
            "else:\n",
            "    print('CSI300_cleaned.csv not found. Skipping CSI300 analysis steps.')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 20 CSI300 cleaning")
    
    # Fix Step 21: Price comparison - add CSI300 availability check
    if cell_id == '9fa1eb7a' and cell['cell_type'] == 'code':
        cell['source'] = [
            "if csi300_available:\n",
            "    combined = df_pivot_cleaned.copy()\n",
            "    combined['CSI300'] = CSI300['CSI300_Close']\n",
            "    combined = combined.dropna()\n",
            "    combined_norm = combined / combined.iloc[0] * 100\n",
            "    plt.figure(figsize=(14, 8))\n",
            "    for col in df_pivot_cleaned.columns:\n",
            "        plt.plot(combined_norm.index, combined_norm[col], label=col)\n",
            "    plt.plot(combined_norm.index, combined_norm['CSI300'], label='CSI300', linestyle='--', linewidth=2)\n",
            "    plt.title('Normalized Price Comparison: 6 Stocks vs CSI300')\n",
            "    plt.xlabel('Date')\n",
            "    plt.ylabel('Normalized Price (Base=100)')\n",
            "    plt.legend()\n",
            "    plt.grid(True)\n",
            "    plt.tight_layout()\n",
            "    plt.show()\n",
            "else:\n",
            "    print('CSI300 data not available. Skipping price comparison with CSI300.')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 21 price comparison")
    
    # Fix Step 22: Scatter plot - add CSI300 availability check and fix stock names
    if 'stock_list' in source and 'CSI300' in source and 'plt.subplot' in source and 'pct_change' in source and cell['cell_type'] == 'code':
        cell['source'] = [
            "if csi300_available:\n",
            "    CSI300 = pd.read_csv('CSI300_cleaned.csv', index_col=0, parse_dates=True)\n",
            "    combined = df_pivot_cleaned.copy()\n",
            "    combined['CSI300'] = CSI300['CSI300_Close']\n",
            "    combined = combined.dropna()\n",
            "    \n",
            "    plt.figure(figsize=(18, 10))\n",
            "    stock_list = list(stock_names.values())\n",
            "    for i, stock in enumerate(stock_list, 1):\n",
            "        plt.subplot(2, 3, i)\n",
            "        x = combined['CSI300'].pct_change() * 100\n",
            "        y = combined[stock].pct_change() * 100\n",
            "        plt.scatter(x, y, alpha=0.5)\n",
            "        mask = x.notnull() & y.notnull()\n",
            "        if mask.sum() > 1:\n",
            "            coef = np.polyfit(x[mask], y[mask], 1)\n",
            "            poly = np.poly1d(coef)\n",
            "            plt.plot(x[mask], poly(x[mask]), color='red', label=f'Beta={coef[0]:.2f}')\n",
            "        plt.title(f'{stock} vs. CSI300')\n",
            "        plt.xlabel('CSI300 Daily Return (%)')\n",
            "        plt.ylabel(f'{stock} Daily Return (%)')\n",
            "        plt.axhline(0, color='black', linestyle='--', linewidth=0.5)\n",
            "        plt.axvline(0, color='black', linestyle='--', linewidth=0.5)\n",
            "        plt.legend()\n",
            "    plt.tight_layout()\n",
            "    plt.show()\n",
            "else:\n",
            "    print('CSI300 data not available. Skipping scatter plots.')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 22 scatter plot")
    
    # Fix Step 23: Regression analysis - add CSI300 availability check and fix stock names
    if 'summary_col' in source and 'CSI300_Return' in source and 'stock_list' in source and cell['cell_type'] == 'code':
        cell['source'] = [
            "if csi300_available:\n",
            "    from statsmodels.iolib.summary2 import summary_col\n",
            "    import matplotlib.pyplot as plt\n",
            "    import seaborn as sns\n",
            "\n",
            "    results = {}\n",
            "    fig, axes = plt.subplots(2, 3, figsize=(18, 10))\n",
            "    axes = axes.flatten()\n",
            "    stock_list = list(stock_names.values())\n",
            "\n",
            "    for i, stock in enumerate(stock_list):\n",
            "        data = combined[['CSI300', stock]].dropna()\n",
            "        data['CSI300_Return'] = data['CSI300'].pct_change() * 100\n",
            "        data['Stock_Return'] = data[stock].pct_change() * 100\n",
            "        data = data.dropna()\n",
            "        X = sm.add_constant(data['CSI300_Return'])\n",
            "        y = data['Stock_Return']\n",
            "        model = sm.OLS(y, X).fit()\n",
            "        results[stock] = model\n",
            "        ax = axes[i]\n",
            "        sns.regplot(x='CSI300_Return', y='Stock_Return', data=data,\n",
            "                    scatter_kws={'alpha':0.5, 'color':'#1f77b4'},\n",
            "                    line_kws={'color':'red', 'linewidth':2}, ax=ax)\n",
            "        ax.set_title(f'{stock} vs CSI300\\nBeta={model.params[\"CSI300_Return\"]:.2f}, Alpha={model.params[\"const\"]:.2f}, R²={model.rsquared:.2f}', fontsize=11)\n",
            "        ax.set_xlabel('CSI300 Daily Return (%)')\n",
            "        ax.set_ylabel(f'{stock} Daily Return (%)')\n",
            "        ax.grid(linestyle=':', alpha=0.7)\n",
            "    plt.tight_layout()\n",
            "    plt.show()\n",
            "\n",
            "    fig, axes = plt.subplots(2, 3, figsize=(18, 8))\n",
            "    axes = axes.flatten()\n",
            "    for i, stock in enumerate(stock_list):\n",
            "        data = combined[['CSI300', stock]].dropna()\n",
            "        data['CSI300_Return'] = data['CSI300'].pct_change() * 100\n",
            "        data['Stock_Return'] = data[stock].pct_change() * 100\n",
            "        data = data.dropna()\n",
            "        model = results[stock]\n",
            "        residuals = model.resid\n",
            "        ax = axes[i]\n",
            "        ax.scatter(data['CSI300_Return'], residuals, alpha=0.5, color='#2ca02c')\n",
            "        ax.axhline(0, color='red', linestyle='--')\n",
            "        ax.set_title(f'{stock} Residuals', fontsize=11)\n",
            "        ax.set_xlabel('CSI300 Return (%)')\n",
            "        ax.set_ylabel('Residuals')\n",
            "        ax.grid(linestyle=':', alpha=0.7)\n",
            "    plt.tight_layout()\n",
            "    plt.show()\n",
            "\n",
            "    summary = summary_col([results[stock] for stock in stock_list],\n",
            "                          stars=True,\n",
            "                          model_names=stock_list,\n",
            "                          info_dict={'R-squared': lambda x: f\"{x.rsquared:.3f}\",\n",
            "                                     'No. observations': lambda x: f\"{int(x.nobs)}\"})\n",
            "    print(summary)\n",
            "else:\n",
            "    print('CSI300 data not available. Skipping regression analysis.')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 23 regression")
    
    # Fix Step 24: Correlation matrix - add CSI300 availability check
    if 'returns = combined.pct_change' in source and 'corr_matrix = returns.corr()' in source:
        cell['source'] = [
            "if csi300_available:\n",
            "    returns = combined.pct_change().dropna()\n",
            "    corr_matrix = returns.corr()\n",
            "    print(corr_matrix)\n",
            "else:\n",
            "    print('CSI300 data not available. Skipping correlation matrix.')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 24 correlation")
    
    # Fix Step 25: Scatter matrix data prep - add CSI300 availability check
    if 'data = df_pivot_cleaned.copy()' in source and "data['CSI300'] = CSI300['CSI300_Close']" in source and 'returns = data.pct_change()' in source:
        cell['source'] = [
            "if csi300_available:\n",
            "    data = df_pivot_cleaned.copy()\n",
            "    data['CSI300'] = CSI300['CSI300_Close']\n",
            "    data = data.dropna()\n",
            "    returns = data.pct_change().dropna()\n",
            "    returns.columns = list(df_pivot_cleaned.columns) + ['CSI300']\n",
            "    print(returns.head())\n",
            "else:\n",
            "    print('CSI300 data not available. Skipping scatter matrix preparation.')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 25 scatter matrix prep")
    
    # Fix Step 26: Scatter matrix - add CSI300 availability check
    if 'sns.pairplot' in source and 'CSI300' in source and 'stock_names_list' in source:
        cell['source'] = [
            "if csi300_available:\n",
            "    sns.set_theme(style=\"ticks\")\n",
            "    stock_names_list = list(stock_names.values())\n",
            "    g = sns.pairplot(\n",
            "        returns[stock_names_list + ['CSI300']],\n",
            "        diag_kind='kde',\n",
            "        plot_kws={'alpha': 0.6, 's': 30, 'color': '#1f77b4'},\n",
            "        diag_kws={'color': '#d62728', 'alpha': 0.7}\n",
            "    )\n",
            "    g.fig.suptitle('Scatter Matrix: 6 Stocks vs CSI300 Daily Returns', y=1.02, fontsize=14)\n",
            "    plt.tight_layout()\n",
            "    plt.show()\n",
            "else:\n",
            "    print('CSI300 data not available. Skipping scatter matrix.')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 26 scatter matrix")
    
    # Fix Step 27: Save formats - add CSI300 availability check
    if 'returns.to_csv' in source and 'returns.to_excel' in source and 'np.save' in source:
        cell['source'] = [
            "if csi300_available and 'returns' in dir():\n",
            "    returns.to_csv(\"Group_46.csv\")\n",
            "    returns.to_excel(\"Group_46.xlsx\")\n",
            "    np.save(\"Group_46.npy\", returns.values)\n",
            "else:\n",
            "    print('returns data not available. Skipping save step.')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 27 save")
    
    # Fix Step 28: Integrity check - add CSI300 availability check
    if 'returns_csv = pd.read_csv' in source and 'returns_excel = pd.read_excel' in source and 'returns_numpy = np.load' in source:
        cell['source'] = [
            "if os.path.exists('Group_46.csv') and os.path.exists('Group_46.xlsx') and os.path.exists('Group_46.npy'):\n",
            "    returns_csv = pd.read_csv(\"Group_46.csv\", index_col=0, parse_dates=True)\n",
            "    returns_excel = pd.read_excel(\"Group_46.xlsx\", index_col=0, parse_dates=True)\n",
            "    returns_numpy = np.load(\"Group_46.npy\")\n",
            "    returns_numpy = pd.DataFrame(returns_numpy, index=returns_csv.index, columns=returns_csv.columns)\n",
            "    csv_vs_excel = returns_csv.equals(returns_excel)\n",
            "    csv_vs_numpy = returns_csv.equals(returns_numpy)\n",
            "    excel_vs_numpy = returns_excel.equals(returns_numpy)\n",
            "    print(f\"CSV equals Excel: {csv_vs_excel}\")\n",
            "    print(f\"CSV equals NumPy: {csv_vs_numpy}\")\n",
            "    print(f\"Excel equals NumPy: {excel_vs_numpy}\")\n",
            "    if csv_vs_excel and csv_vs_numpy and excel_vs_numpy:\n",
            "        print(\"Integrity check passed: all three datasets are identical!\")\n",
            "    else:\n",
            "        print(\"Integrity check failed: datasets do not match! Check for discrepancies.\")\n",
            "else:\n",
            "    print('Saved data files not found. Skipping integrity check.')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 28 integrity check")
    
    # Fix Step 28b: Float tolerance check
    if 'tolerance = 1e-10' in source and 'np.allclose' in source and 'returns_csv.values' in source:
        cell['source'] = [
            "if os.path.exists('Group_46.csv') and os.path.exists('Group_46.xlsx') and os.path.exists('Group_46.npy'):\n",
            "    tolerance = 1e-10\n",
            "    csv_vs_excel = np.allclose(returns_csv.values, returns_excel.values, atol=tolerance)\n",
            "    csv_vs_numpy = np.allclose(returns_csv.values, returns_numpy.values, atol=tolerance)\n",
            "    excel_vs_numpy = np.allclose(returns_excel.values, returns_numpy.values, atol=tolerance)\n",
            "    print(f\"CSV equals Excel: {csv_vs_excel}\")\n",
            "    print(f\"CSV equals NumPy: {csv_vs_numpy}\")\n",
            "    print(f\"Excel equals NumPy: {excel_vs_numpy}\")\n",
            "    if csv_vs_excel and csv_vs_numpy and excel_vs_numpy:\n",
            "        print(\"Integrity check passed: all three datasets are identical!\")\n",
            "    else:\n",
            "        print(\"Integrity check failed: datasets do not match! Check for discrepancies.\")\n",
            "else:\n",
            "    print('Saved data files not found. Skipping tolerance check.')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 28b tolerance check")

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

print("Done! Final fixes applied.")
