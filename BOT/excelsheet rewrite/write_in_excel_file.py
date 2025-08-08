from openpyxl import Workbook

# Create a workbook and select the active worksheet
wb = Workbook()
ws = wb.active

# Write data to cells
ws['D1'] = "breed"
ws['E1'] = "Age"
ws.append(["Alice", 30])
ws.append(["Bob", 25])

# Save the workbook
wb.save("stylesheet.xlsx")
