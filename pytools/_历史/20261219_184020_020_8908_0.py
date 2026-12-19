import sys, json
result = {"python": sys.version.split()[0], "ok": True}
try:
    import openpyxl
    from openpyxl import Workbook
    wb = Workbook(); ws = wb.active; ws["A1"] = "smoke"; ws["A2"] = 42
    wb.save("FengchongAgent_Ready/_smoke_test.xlsx")
    from openpyxl import load_workbook
    v = load_workbook("FengchongAgent_Ready/_smoke_test.xlsx").active["A2"].value
    result["openpyxl"] = openpyxl.__version__
    result["xlsx_roundtrip"] = "PASS" if v == 42 else "FAIL"
except Exception as e:
    result["xlsx_roundtrip"] = f"FAIL: {e}"
print(json.dumps(result, ensure_ascii=False))