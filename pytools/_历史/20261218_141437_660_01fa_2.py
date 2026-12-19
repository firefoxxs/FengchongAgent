import wcwidth
print("AUTOINSTALL_OK", wcwidth.__name__ in wcwidth.table_wide.__doc__ or "imported", flush=True)