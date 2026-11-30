# Importing libraries
import tkinter as tk
from tkinter import filedialog
from pypdf import PdfWriter
import os

# Creating a global variable
selected_pdfs = []
# root.title("PDF Selector")

# Defining the select pdf function
def select_pdfs():
    global selected_pdfs
    file_paths = filedialog.askopenfilenames(
        title='Select PDF files',
        filetypes=[("PDF files", "*.pdf")]
    )

    if file_paths:
        selected_pdfs = list(file_paths)
        status_label.config(text=f"{len(selected_pdfs)} PDF(s) selected!")
        file_listbox.delete(0, tk.END)
        
        for pdf in selected_pdfs:
            file_listbox.insert(tk.END, pdf)

    return selected_pdfs

# Defining Process files
def process_files():
    print("Ready to process:", selected_pdfs)


def pdf_merger(selected_pdfs, output):

    try:
        merger = PdfWriter()
        # pdfs = [pdf for pdf in selected_pdfs if pdf.lower() != 'done']
        for pdf in selected_pdfs:
            merger.append(pdf)

        # Save result
        merger.write(output)
        merger.close()
    
    except Exception as e:
        print("Error:", e)

root = tk.Tk()
root.geometry("500x300")
root.title('PDF selector')

# Creating a pdf selection button
select_btn = tk.Button(
    root,
    text='Select pdf',
    command=select_pdfs,
    padx=10,
    pady=5
)
select_btn.pack(pady=10)

status_label = tk.Label(root, text="No file selected")
status_label.pack()
file_listbox = tk.Listbox(root, width=70, height=8)
file_listbox.pack(pady=10, padx=10)

# Creating a done button
done_btn = tk.Button(
    root,
    text='Done / Process',
    command=process_files,
    bg="#4CAF50",
    fg='white',
    padx=10,
    pady=5
)
done_btn.pack(pady=5)

output = input("Enter the name of the output pdf: ").strip()
pdf_merger(selected_pdfs, output)

# Starting the event loop
root.mainloop()


