filename ="hello.txt"

with open(filename,"r") as file:
    raw_note =file.read()
    
lines =[
    line.strip()
    for line in raw_note.split()
    if line.strip()
]
clean_note =" ".join(lines)
metadata={
    "filename" : filename,
    "w_count" : len(clean_note.split()), 
    "c_count" : len(clean_note)
}

print("Clean Notes :" ,clean_note)
print("Metadata :",metadata)

print("-------------------------------------------------------------------------------------------------------------")
