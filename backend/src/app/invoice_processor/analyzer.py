from .extractor import PDFExtractor
from .parser import XMLParser
from typing import Dict, Any, Optional
import os

class InvoiceAnalyzer:
    @staticmethod
    def process_file(file_path: str) -> Dict[str, Any]:
        ext = os.path.splitext(file_path)[1].lower()
        
        if ext == ".pdf":
            extractor = PDFExtractor(file_path)
            return extractor.extract()
        elif ext == ".xml":
            parser = XMLParser(file_path)
            return parser.parse()
        else:
            # For images, we would use OCR here
            return {}
