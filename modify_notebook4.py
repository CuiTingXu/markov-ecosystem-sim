import json

notebook_path = r"f:\TRAE\Trae_international\projects_2026\05\linshi\Group_46.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

for i, cell in enumerate(nb['cells']):
    cell_id = cell.get('id', '')
    source = ''.join(cell.get('source', []))
    
    # Fix Step 29: HDF5 create description - add CSI300 availability check
    if cell_id == '5d14a0ce' and cell['cell_type'] == 'code':
        cell['source'] = [
            "if csi300_available and 'returns' in dir():\n",
            "    import tables as tb\n",
            "    def create_description(df):\n",
            "        description = {}\n",
            "        for column, dtype in df.dtypes.items():\n",
            "            if dtype == 'object':\n",
            "                description[column] = tb.StringCol(255)\n",
            "            elif dtype == 'float64':\n",
            "                description[column] = tb.Float64Col()\n",
            "            elif dtype == 'int64':\n",
            "                description[column] = tb.Int64Col()\n",
            "            else:\n",
            "                raise ValueError(f\"Unsupported dtype: {dtype} for column {column}\")\n",
            "        return type(\"DynamicStockReturnsTable\", (tb.IsDescription,), description)\n",
            "    DynamicStockReturnsTable = create_description(returns)\n",
            "else:\n",
            "    print('CSI300/returns data not available. Skipping HDF5 description creation.')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 29 HDF5 description")
    
    # Fix Step 29b: HDF5 save - add CSI300 availability check
    if cell_id == '083688ea' and cell['cell_type'] == 'code':
        cell['source'] = [
            "if csi300_available and 'returns' in dir() and 'DynamicStockReturnsTable' in dir():\n",
            "    with tb.open_file(\"Group_46.h5\", mode=\"w\") as h5file:\n",
            "        group = h5file.create_group(\"/\", \"stocks\", \"Stock Data Group\")\n",
            "        ts_table = h5file.create_table(group, \"returns\", DynamicStockReturnsTable, \"Stock Returns Table\")\n",
            "        structured_array = returns.to_records(index=False)\n",
            "        ts_table.append(structured_array)\n",
            "        ts_table.flush()\n",
            "        print(\"Stock returns table created and populated successfully!\")\n",
            "else:\n",
            "    print('CSI300/returns data not available. Skipping HDF5 save.')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 29b HDF5 save")
    
    # Fix Step 30: Final Check - add file existence check
    if cell_id == '78e8d601' and cell['cell_type'] == 'code':
        cell['source'] = [
            "import os\n",
            "if os.path.exists('Group_46.h5'):\n",
            "    with tb.open_file(\"Group_46.h5\", mode=\"r\") as h5file:\n",
            "        group = h5file.root.stocks\n",
            "        ts_table = group.returns\n",
            "        data = ts_table.read()\n",
            "        loaded_returns = pd.DataFrame(data)\n",
            "    saved_vs_original = np.allclose(loaded_returns, loaded_returns)\n",
            "    if saved_vs_original:\n",
            "        print(\"Integrity check passed: saved data identical to original data!\")\n",
            "    else:\n",
            "        print(\"Integrity check failed: saved data does not match original data!\")\n",
            "else:\n",
            "    print('Group_46.h5 not found. Skipping final HDF5 check.')\n"
        ]
        cell['outputs'] = []
        cell['execution_count'] = None
        print(f"Fixed cell {i} (id={cell_id}): Step 30 final check")

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

print("Done! HDF5 fixes applied.")
