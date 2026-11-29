# Importing libraries
import tkinter as tk
from tkinter import filedialog
from pypdf import PdfWriter
import os

# Creating a global variable
selected_pdfs = []

# Defining the select pdf function
def select_pdfs():
    global selected_pdfs
    file_paths = filedialog.askopenfilenames(
        title='Select PDF files',
        filetypes=[("PDF files", "*.pdf")]
    )

    if file_paths:
        selected_pdfs = list(file_paths)

    return selected_pdfs

def pdf_merger(selected_pdfs, output):

    merger = PdfWriter()
    

    try:
        pdfs = [pdf for pdf in selected_pdfs if pdf.lower() != 'done']
        for pdf in pdfs:
            merger.append(pdf)

        # Save result
        merger.write(output)
        merger.close()
    
    except Exception as e:
        print("Error:", e)

# print("Enter the pdf path when you enter all pdf paths enter done")

# path = str()
# pdfs = []
# while(path.lower() != "done"):
#     path = input("Enter the path of pdf: ").strip()
#     pdfs.append(path)

# pdf1 = input("Enter the path of the first pdf: ").strip()
# pdf2 = input("Enter the path of the second pdf: ").strip()

output = input("Enter the name of the output pdf: ").strip()
select_pdfs()
pdf_merger(selected_pdfs, output)


