from typing import List, Dict, Any
import os
from pypdf import PdfReader

class PDFParser:
    """
    Service responsible for loading PDF files, extracting page-by-page text
   
    """

    
       
    def parse_pdf(self, file_path: str) -> List[Dict[str, Any]]:
        """
        Extract clean text page-by-page from a PDF file.
        
        Args:
            file_path (str): The filesystem path to the target PDF file.
            
        Returns:
            List[Dict[str, Any]]: A list of dictionaries containing page index and extracted text.
                                  Example: [{"page_num": 1, "text": "Page text..."}]
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"PDF document not found at: {file_path}")

        pages_data = []
        try:
            reader = PdfReader(file_path)
            for page_index, page in enumerate(reader.pages):
                page_text = page.extract_text()
                
                if page_text:
                    # Clean double spacing, trailing whitespaces, and standard line feeds
                    cleaned_text = " ".join(page_text.split())
                    pages_data.append({
                        "page_num": page_index + 1,
                        "text": cleaned_text
                    })
        except Exception as e:
            raise RuntimeError(f"Failed to read or parse PDF file {file_path}: {str(e)}") from e
            
        return pages_data

   