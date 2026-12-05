from pathlib import Path

file = Path("/home/chan/crime-analysis-project/data/Processed_Data/crimedataset.csv")

print("Name of the file :", file.name)

size = file.stat().st_size

print("Size of the file:", size/1024, "KB")  

print("Path of the file:", file.parent)
