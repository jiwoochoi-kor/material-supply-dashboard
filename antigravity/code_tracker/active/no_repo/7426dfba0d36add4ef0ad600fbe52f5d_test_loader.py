•try:
    import data_loader
    print("Import successful")
    
    dfs = data_loader.load_data()
    print("Keys located:", dfs.keys())
    
    for key, df in dfs.items():
        print(f"[{key}] Shape: {df.shape}")
        if not df.empty:
            print(f"[{key}] Head:\n{df.head(2)}")
        else:
            print(f"[{key}] DataFrame is empty")

    shortage = data_loader.get_shortage_report(dfs)
    print(f"[Shortage Report] Shape: {shortage.shape}")

except Exception as e:
    print(f"Error: {e}")
•*cascade082-file:///C:/Users/choij/.gemini/test_loader.py