import os


directory = "D:\\Monthly Card Auto Upload\\uploading_files"
files = os.listdir(directory)


for f in files:
    if "-" not in f:
        print(f)



for f in files:
    
    if ".pdf.pdf" in f:
        new_name = f.replace(".pdf.pdf", ".pdf")
        old_file = os.path.join(directory, f)
        new_file = os.path.join(directory, new_name) 
        os.rename(old_file, new_file)
        print(f"Renamed: {f} to {new_name}")

print("done")





#os.rename