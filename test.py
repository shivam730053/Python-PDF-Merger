# pdfs = input("Enter all the pdf path here by seperating commas(,) for example pdf1, pdf2, pdf3").strip().split(',')
# print(pdfs)

# path = None
# pdfs = []
# while(path != "done"):
#     path = input("Enter the path of pdf: ").strip().lower()
#     pdfs.append(path)

# pdfs = [pdf for pdf in pdfs if pdf.lower() != 'done']
# print(pdfs)

# import tkinter as tk
# from tkinter import filedialog
 
# selected_pdfs = []

# def select_pdfs():
#     global selected_pdfs

#     file_paths = filedialog.askopenfilenames(
#         title="Select PDF Files",
#         filetypes=[('PDF Files', '*.pdf')]
#     )

#     selected_pdfs = list(file_paths)
#     print(selected_pdfs)

# select_pdfs()


import tkinter as tk
from tkinter import filedialog, messagebox
from pypdf import PdfWriter
import os

selected_pdfs = []

def select_pdfs():
    global selected_pdfs

    file_paths = filedialog.askopenfilenames(
        title="Select PDF files",
        filetypes=[("PDF Files", "*.pdf")]
    )

    if file_paths:
        selected_pdfs = list(file_paths)

    return selected_pdfs


def pdf_merger(selected_pdfs, output):
    merger = PdfWriter()

    try:
        for pdf in selected_pdfs:
            merger.append(pdf)

        merger.write(output)
        messagebox.showinfo(
            "Success",
            f"PDFs merged successfully!\nSaved to: {output}"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))

    finally:
        merger.close()


def main():
    root = tk.Tk()
    root.withdraw()

    pdfs = select_pdfs()

    if not pdfs:
        messagebox.showwarning("Warning", "No PDFs selected.")
        root.destroy()
        return

    output = filedialog.asksaveasfilename(
        title="Save merged PDF",
        defaultextension=".pdf",
        filetypes=[("PDF Files", "*.pdf")]
    )

    if output:
        pdf_merger(pdfs, output)

    root.destroy()


if __name__ == "__main__":
    main()
