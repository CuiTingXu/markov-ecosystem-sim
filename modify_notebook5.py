import json

notebook_path = r"f:\TRAE\Trae_international\projects_2026\05\linshi\Group_46.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

for i, cell in enumerate(nb['cells']):
    cell_id = cell.get('id', '')
    source = ''.join(cell.get('source', []))
    
    # Fix Step 7: Wharton data loading - date is already YYYY-MM-DD format
    if cell_id == '814511fd' and cell['cell_type'] == 'code':
        cell['source'] = [
            "wharton_file = r'f:\\TRAE\\Trae_international\\projects_2026\\05\\linshi\\jtwcpeumpjtmbpf6.csv'\n",
            "\n",
            "df_wharton = pd.read_csv(wharton_file)\n",
            "\n",
            "df_wharton['date'] = pd.to_datetime(df_wharton['date'])\n",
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
            "df_pivot = df_wharton.pivot_table(index='date', columns='TICKER', values='PRC')\n",
            "df_pivot = df_pivot.rename(columns=stock_names_wharton)\n",
            "\n",
            "print(df_pivot.head())\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 7 Wharton data loading")

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

print("Done! Wharton date format fix applied.")
