from document_reader import extract_text_from_pdf
from text_chunker import chunk_text

if __name__ == "__main__":        
    text = extract_text_from_pdf("sample.pdf")
    chunks = chunk_text(text)

    print(f"Total chunks: {len(chunks)}")
    print(chunks[:2])