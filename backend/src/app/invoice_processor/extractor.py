import pdfplumber
from typing import Dict, Any, Optional, List
import re
from datetime import datetime

class PDFExtractor:
    """
    Generic PDF invoice extractor with provider-specific strategies.
    Automatically detects the provider and applies the appropriate parsing logic.
    """
    
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.providers = {
            "Vodafone": self._parse_vodafone,
            "Telefónica": self._parse_telefonica,  # Movistar
            "Acens": self._parse_acens,  # TSOLMAN / Telefónica Soluciones
            # Add more providers here
        }

    def extract(self) -> Dict[str, Any]:
        data = {
            "invoice_number": None,
            "issuer_name": None,
            "issuer_tax_id": None,
            "receiver_name": None,
            "receiver_tax_id": None,
            "date_issued": None,
            "date_due": None,
            "subtotal": 0.0,
            "tax_amount": 0.0,
            "total_amount": 0.0,
            "currency": "EUR",
            "payment_method": None,
            "line_items_count": 0,
            "raw_text": ""
        }

        try:
            with pdfplumber.open(self.file_path) as pdf:
                full_text = ""
                for page in pdf.pages:
                    full_text += page.extract_text() or ""
                
                data["raw_text"] = full_text
                
                # Auto-detect provider and apply specific strategy
                detected_provider = self._detect_provider(full_text)
                if detected_provider and detected_provider in self.providers:
                    self.providers[detected_provider](full_text, data)
                else:
                    # Fallback to generic extraction
                    self._parse_generic(full_text, data)
                    
        except Exception as e:
            print(f"Error extracting PDF: {e}")
            
        return data

    def _detect_provider(self, text: str) -> Optional[str]:
        """Automatically detect the invoice provider from text content."""
        # Acens (TSOLMAN / Telefónica Soluciones)
        if "acens.com" in text or "TSOLMAN" in text or "Telefónica Soluciones" in text:
            return "Acens"
        
        # Telefónica/Movistar-specific patterns
        telefonica_patterns = ["SoloVozBM", "QuotesMensuals", "Domiciliacióbancària", "Movistar"]
        if any(pattern in text for pattern in telefonica_patterns):
            return "Telefónica"
        
        # Telefónica invoice number format: 28-J5M0-099766 or TA7JO
        if re.search(r"Factura\d{2}-[A-Z0-9]{4}-\d{6}", text) or "TA7JO" in text:
            return "Telefónica"
        
        # General provider matching
        for provider in self.providers.keys():
            if provider.lower() in text.lower():
                return provider
        
        return None

    def _parse_vodafone(self, text: str, data: Dict[str, Any]):
        """Vodafone España specific extraction logic."""
        data["issuer_name"] = "Vodafone España, S.A.U."
        data["currency"] = "EUR"
        
        # Invoice Number
        inv_match = re.search(r"N[ºo].*factura:?\s*([A-Z0-9]+)", text, re.IGNORECASE)
        if inv_match:
            data["invoice_number"] = inv_match.group(1).strip()

        # Dates
        date_match = re.search(r"Fecha.*emisi[oó]n:?\s*(\d{2}/\d{2}/\d{4})", text, re.IGNORECASE)
        if date_match:
            data["date_issued"] = datetime.strptime(date_match.group(1), "%d/%m/%Y")
            
        due_match = re.search(r"Fecha.*vencimiento:?\s*(\d{2}/\d{2}/\d{4})", text, re.IGNORECASE)
        if due_match:
            data["date_due"] = datetime.strptime(due_match.group(1), "%d/%m/%Y")

        # Amounts
        base_match = re.search(r"Base imponible.*?\)\s*([\d,.]+)", text, re.IGNORECASE)
        if base_match:
            data["subtotal"] = self._clean_price(base_match.group(1))

        tax_match = re.search(r"IVA.*?\)\s*([\d,.]+)", text, re.IGNORECASE)
        if tax_match:
            data["tax_amount"] = self._clean_price(tax_match.group(1))
            
        total_match = re.search(r"Total Factura\s*([\d,.]+)", text, re.IGNORECASE)
        if total_match:
            data["total_amount"] = self._clean_price(total_match.group(1))

        # Payment Method
        if "Domiciliación" in text:
            data["payment_method"] = "Domiciliación Bancaria"
        elif "Transferencia" in text:
            data["payment_method"] = "Transferencia"
            
        # Line count (phone numbers)
        line_matches = re.findall(r"\b[679]\d{8}\b", text)
        data["line_items_count"] = len(set(line_matches))

    def _parse_telefonica(self, text: str, data: Dict[str, Any]):
        """Parse Movistar/Telefónica invoices with enhanced patterns."""
        
        # Issuer name - Telefónica/Movistar
        if "Telefónica" in text or "TELEFONICA" in text:
            data["issuer_name"] = "Telefónica de España, S.A.U."
        elif "Movistar" in text:
            data["issuer_name"] = "Movistar (Telefónica)"
        else:
            # Infer from services if not explicit
            if "Movistar Internet" in text or "SoloVozBM" in text:
                data["issuer_name"] = "Movistar (Telefónica)"
        
        # Invoice number - multiple formats
        # Format 1: Factura28-J5M0-099766
        inv_match = re.search(r"Factura(\d{2}-[A-Z0-9]{4}-\d{6})", text)
        if inv_match:
            data["invoice_number"] = inv_match.group(1)
        else:
            # Format 2: Factura [ALPHANUMERIC]
            inv_match2 = re.search(r"Factura\s*([A-Z0-9]+)", text)
            if inv_match2:
                data["invoice_number"] = inv_match2.group(1)
        
        # Date - Spanish month names
        months = {
            "enero": "01", "febrero": "02", "marzo": "03", "abril": "04",
            "mayo": "05", "junio": "06", "juliol": "07", "agosto": "08",
            "septiembre": "09", "octubre": "10", "novembre": "11", "diciembre": "12",
            "gener": "01", "febrer": "02", "març": "03", "abril": "04",
            "maig": "05", "juny": "06", "juliol": "07", "agost": "08",
            "setembre": "09", "octubre": "10", "novembre": "11", "desembre": "12"
        }
        
        # Try multiple date formats
        # Format 1: "01 Octubre 2025" or "Fecha de factura: 01 Octubre 2025"
        date_match = re.search(r"(?:Fecha de factura:\s*)?(\d{1,2})\s+(\w+)\s+(\d{4})", text, re.IGNORECASE)
        if date_match:
            day = date_match.group(1)
            month_name = date_match.group(2).lower()
            year = date_match.group(3)
            if month_name in months:
                date_str = f"{day}/{months[month_name]}/{year}"
                data["date_issued"] = datetime.strptime(date_str, "%d/%m/%Y")
        
        # Amounts - Movistar format
        # Total(Baseimposable) 0,4516 or "Base imponible: 123,45"
        subtotal_match = re.search(r"(?:Total\s*\(Base\s*imposable\)|Base\s*imponible)\s*:?\s*([\d,]+)", text, re.IGNORECASE)
        if subtotal_match:
            data["subtotal"] = self._clean_price(subtotal_match.group(1))
        
        # IVA(21%) 0,0948 or "IVA 21%: 25,92"
        tax_match = re.search(r"IVA\s*\(?([\d]+)%\)?\s*:?\s*([\d,]+)", text, re.IGNORECASE)
        if tax_match:
            data["tax_amount"] = self._clean_price(tax_match.group(2))
        
        # TOTALapagar(euros) 0,55€ or "TOTAL a pagar 149,37 €"
        total_match = re.search(r"TOTAL\s*a?\s*pagar.*?([\d,]+)\s*€", text, re.IGNORECASE)
        if total_match:
            data["total_amount"] = self._clean_price(total_match.group(1))
        
        # Payment method
        if "Domiciliació" in text or "Domiciliación" in text:
            data["payment_method"] = "Domiciliación Bancaria"
        
        # Services contracted (for better categorization)
        servicios = []
        if "Movistar Internet" in text or "Internet" in text:
            servicios.append("Internet")
        if "Linea Individual" in text or "SoloVozBM" in text:
            servicios.append("Línea telefónica")
        if "Dirección IP estática" in text or "IP estática" in text:
            servicios.append("IP estática")
        
        # Period billed - (16 Set. al 17 Set.) or similar
        periodo_match = re.search(r"\((\d{1,2}\s+\w+\.?\s+a[l]?\s+\d{1,2}\s+\w+\.?)\)", text)
        if periodo_match:
            # Store as metadata (could add a new field if needed)
            pass
        
        # Line items - phone numbers (Spanish mobile format)
        phone_matches = re.findall(r"\b[679]\d{8}\b", text)
        data["line_items_count"] = len(set(phone_matches))


    def _parse_orange(self, text: str, data: Dict[str, Any]):
        """Orange specific extraction logic."""
        data["issuer_name"] = "Orange Espagne, S.A.U."
        data["currency"] = "EUR"
        
        # Add Orange-specific patterns here
        self._parse_generic(text, data)

    def _parse_acens(self, text: str, data: Dict[str, Any]):
        """Acens (TSOLMAN/Telefónica Soluciones) specific extraction logic."""
        data["issuer_name"] = "Telefónica Soluciones de Informática y Comunicaciones de España, S.A.U."
        data["currency"] = "EUR"
        
        # Invoice Number - Format: TSOLMAN/426610
        inv_match = re.search(r"N[ºo].*Factura:?\s*([A-Z0-9/]+)", text, re.IGNORECASE)
        if inv_match:
            data["invoice_number"] = inv_match.group(1).strip()
        
        # Dates
        date_match = re.search(r"Fecha factura:?\s*(\d{2}/\d{2}/\d{4})", text, re.IGNORECASE)
        if date_match:
            data["date_issued"] = datetime.strptime(date_match.group(1), "%d/%m/%Y")
        
        due_match = re.search(r"Fecha vencimiento:?\s*(\d{2}/\d{2}/\d{4})", text, re.IGNORECASE)
        if due_match:
            data["date_due"] = datetime.strptime(due_match.group(1), "%d/%m/%Y")
        
        # Amounts - TSOLMAN format
        # Importe Neto 487,39 €
        subtotal_match = re.search(r"Importe Neto\s+([\d,.]+)\s*€", text, re.IGNORECASE)
        if subtotal_match:
            data["subtotal"] = self._clean_price(subtotal_match.group(1))
        
        # IVA 21% 102,35 €
        tax_match = re.search(r"IVA.*?([\d,.]+)\s*€", text, re.IGNORECASE)
        if tax_match:
            data["tax_amount"] = self._clean_price(tax_match.group(1))
        
        # TOTAL FACTURA 589,74 €
        total_match = re.search(r"TOTAL FACTURA\s+([\d,.]+)\s*€", text, re.IGNORECASE)
        if total_match:
            data["total_amount"] = self._clean_price(total_match.group(1))
        
        # Payment Method
        if "Domiciliación" in text or "Domiciliación bancaria" in text:
            data["payment_method"] = "Domiciliación Bancaria"
        
        # Line items count - count service contracts
        contract_matches = re.findall(r"\d+,\d+\s+\d+\s+Cuota:", text)
        data["line_items_count"] = len(contract_matches)

    def _parse_generic(self, text: str, data: Dict[str, Any]):
        """
        Generic fallback extraction for unknown providers.
        Uses common patterns found in most Spanish invoices.
        """
        
        # Try to detect issuer name (usually at the top)
        if not data.get("issuer_name"):
            issuer_patterns = [
                r"^([A-ZÁÉÍÓÚÑ][A-Za-záéíóúñ\s,\.]+(?:S\.L\.|S\.A\.|S\.A\.U\.))",
                r"Emisor:?\s*([A-Za-záéíóúñ\s,\.]+(?:S\.L\.|S\.A\.|S\.A\.U\.))",
            ]
            for pattern in issuer_patterns:
                match = re.search(pattern, text, re.MULTILINE)
                if match:
                    data["issuer_name"] = match.group(1).strip()
                    break
        
        # Invoice number - common patterns
        if not data.get("invoice_number"):
            inv_patterns = [
                r"(?:Factura|Invoice|Folio|N[ºo])[:\s]+#?([A-Z0-9-]+)",
                r"Número.*factura:?\s*([A-Z0-9-]+)",
            ]
            for pattern in inv_patterns:
                match = re.search(pattern, text, re.IGNORECASE)
                if match:
                    data["invoice_number"] = match.group(1).strip()
                    break
        
        # Dates - multiple formats
        if not data.get("date_issued"):
            date_patterns = [
                (r"Fecha.*emisi[oó]n:?\s*(\d{2}/\d{2}/\d{4})", "%d/%m/%Y"),
                (r"Fecha:?\s*(\d{2}/\d{2}/\d{4})", "%d/%m/%Y"),
                (r"Date:?\s*(\d{4}-\d{2}-\d{2})", "%Y-%m-%d"),
            ]
            for pattern, fmt in date_patterns:
                match = re.search(pattern, text, re.IGNORECASE)
                if match:
                    try:
                        data["date_issued"] = datetime.strptime(match.group(1), fmt)
                        break
                    except:
                        pass
        
        # Due date
        if not data.get("date_due"):
            due_patterns = [
                (r"Fecha.*vencimiento:?\s*(\d{2}/\d{2}/\d{4})", "%d/%m/%Y"),
                (r"Vencimiento:?\s*(\d{2}/\d{2}/\d{4})", "%d/%m/%Y"),
            ]
            for pattern, fmt in due_patterns:
                match = re.search(pattern, text, re.IGNORECASE)
                if match:
                    try:
                        data["date_due"] = datetime.strptime(match.group(1), fmt)
                        break
                    except:
                        pass
        
        # Amounts - try multiple patterns
        if not data.get("total_amount"):
            total_patterns = [
                r"Total[:\s]+€?\s*([\d,.]+)",
                r"Importe total[:\s]+€?\s*([\d,.]+)",
                r"Total Factura[:\s]+€?\s*([\d,.]+)",
            ]
            for pattern in total_patterns:
                match = re.search(pattern, text, re.IGNORECASE)
                if match:
                    data["total_amount"] = self._clean_price(match.group(1))
                    break
        
        if not data.get("subtotal"):
            subtotal_patterns = [
                r"Base imponible[:\s]+€?\s*([\d,.]+)",
                r"Subtotal[:\s]+€?\s*([\d,.]+)",
            ]
            for pattern in subtotal_patterns:
                match = re.search(pattern, text, re.IGNORECASE)
                if match:
                    data["subtotal"] = self._clean_price(match.group(1))
                    break
        
        if not data.get("tax_amount"):
            tax_patterns = [
                r"IVA[:\s]+€?\s*([\d,.]+)",
                r"Tax[:\s]+€?\s*([\d,.]+)",
            ]
            for pattern in tax_patterns:
                match = re.search(pattern, text, re.IGNORECASE)
                if match:
                    data["tax_amount"] = self._clean_price(match.group(1))
                    break
            
    def _clean_price(self, price_str: str) -> float:
        """
        Standardize price formats:
        - "1.151,75" (European) -> 1151.75
        - "1,151.75" (US) -> 1151.75
        """
        # Detect format by checking last separator
        if ',' in price_str and '.' in price_str:
            # Both present - last one is decimal
            if price_str.rindex(',') > price_str.rindex('.'):
                # European: 1.151,75
                clean = price_str.replace('.', '').replace(',', '.')
            else:
                # US: 1,151.75
                clean = price_str.replace(',', '')
        elif ',' in price_str:
            # Only comma - assume European decimal
            clean = price_str.replace('.', '').replace(',', '.')
        else:
            # Only dot or no separator
            clean = price_str.replace(',', '')
        
        try:
            return float(clean)
        except:
            return 0.0
