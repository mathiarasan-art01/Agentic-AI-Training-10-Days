from pypdf import PdfReader

reader = PdfReader("OOPS LAB RECORD FINAL.pdf")
chunk_size = 120
overlap=20
all_chunks =[]

for page_num, page in enumerate (reader.pages, start=1):
    text = page.extract_text()
    if not text :
        continue
    clean_text =" ".join(text.split()) 
    for start in range (0, len (clean_text),chunk_size - overlap):
        chunk = clean_text[ start:start + chunk_size] 
        all_chunks.append({
            "page" : page_num,
            "text" : chunk
        })
for idx,chunk in enumerate (all_chunks,start=1):
    print(f"chunk {idx} (page{ chunk['page']})")
    print(f"chunk {idx} (page{ chunk['page']}) :  {chunk['text']}")