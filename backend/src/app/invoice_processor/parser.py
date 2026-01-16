from lxml import etree
from typing import Dict, Any
from datetime import datetime

class XMLParser:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def parse(self) -> Dict[str, Any]:
        data = {
            "uuid": None,
            "invoice_number": None,
            "issuer_name": None,
            "issuer_tax_id": None,
            "receiver_name": None,
            "receiver_tax_id": None,
            "date_issued": None,
            "subtotal": 0.0,
            "tax_amount": 0.0,
            "total_amount": 0.0,
            "currency": "MXN",
            "payment_method": None,
            "payment_form": None
        }

        try:
            tree = etree.parse(self.file_path)
            root = tree.getroot()
            
            # Namespaces for CFDI
            ns = {
                'cfdi': 'http://www.sat.gob.mx/cfd/4', # UsuallyCFDI 4.0 or 3.3
                'tfd': 'http://www.sat.gob.mx/TimbreFiscalDigital'
            }
            if 'cfd/3' in root.tag:
                ns['cfdi'] = 'http://www.sat.gob.mx/cfd/3'

            # Header info
            data["invoice_number"] = root.get("Folio")
            data["subtotal"] = float(root.get("SubTotal", 0))
            data["total_amount"] = float(root.get("Total", 0))
            data["currency"] = root.get("Moneda", "MXN")
            data["payment_method"] = root.get("MetodoPago")
            data["payment_form"] = root.get("FormaPago")
            
            date_str = root.get("Fecha")
            if date_str:
                data["date_issued"] = datetime.fromisoformat(date_str)

            # Issuer
            issuer = root.find("cfdi:Emisor", ns)
            if issuer is not None:
                data["issuer_name"] = issuer.get("Nombre")
                data["issuer_tax_id"] = issuer.get("Rfc")

            # Receiver
            receiver = root.find("cfdi:Receptor", ns)
            if receiver is not None:
                data["receiver_name"] = receiver.get("Nombre")
                data["receiver_tax_id"] = receiver.get("Rfc")

            # Totales / Taxes (Simplification)
            impuestos = root.find("cfdi:Impuestos", ns)
            if impuestos is not None:
                data["tax_amount"] = float(impuestos.get("TotalImpuestosTrasladados", 0))

            # Timbre Fiscal (UUID)
            complemento = root.find("cfdi:Complemento", ns)
            if complemento is not None:
                tfd = complemento.find("tfd:TimbreFiscalDigital", ns)
                if tfd is not None:
                    data["uuid"] = tfd.get("UUID")

        except Exception as e:
            print(f"Error parsing XML: {e}")

        return data
