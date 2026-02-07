import openpyxl as xl
from openpyxl.chart import BarChart, Reference

def process_workbook(filename):

    wb=xl.load_workbook(filename)
    sheet=wb["Sheet1"]
    max_rows=0

    for i in range(2,sheet.max_row+1):
        if sheet.cell(i,1).value is not None:
            max_rows +=1

    for row in range(2,max_rows+1):
        cell=sheet.cell(row,3)
        correct=cell.value*0.9
        sheet.cell(row,4).value=correct
        

    values=Reference(sheet,
            min_row=2,
            max_row=max_rows,
            min_col=4,
            max_col=4)

    chart=BarChart()
    chart.add_data(values)
    sheet.add_chart(chart,'e2')
    wb.save(filename)

filename=input("enter the filename:")
filename=filename+".xlsx"
process_workbook(filename)