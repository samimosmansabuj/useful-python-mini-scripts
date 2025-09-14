import PyPDF2

merger = PyPDF2.PdfMerger()

merger.append("application.pdf")
merger.append("Questions_OMR.pdf")

merger.write("merged_documents.pdf")
merger.close()

print("PDF Merged Successfully!")
