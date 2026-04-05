import re

def validate_po(text: str) -> dict:
    """
    Validate purchase order based on predefined 10 rules.
    """
    issues = []
    text_lower = text.lower()

    # 1. PO Number
    if not re.search(r'(po number|po#|purchase order|order number)', text_lower):
        issues.append("PO Number is missing")

    # 2. Vendor Name
    if not re.search(r'(vendor|supplier|from)', text_lower):
        issues.append("Vendor details are missing")

    # 3. Date
    if not re.search(r'(date|issued on)', text_lower):
        issues.append("Date is missing")

    # 4. Total Amount
    if not re.search(r'(total|amount due|grand total)', text_lower):
        issues.append("Total Amount is missing")

    # 5. Currency
    if not re.search(r'(inr|usd|\$|€|rs\.|rupees)', text_lower):
        issues.append("Currency (INR/USD/etc.) is missing")

    # 6. Tax Details
    if not re.search(r'(tax|gst|vat|cgst|sgst)', text_lower):
        issues.append("Tax details are missing")

    # 7. Item List
    if not re.search(r'(item|description|qty|quantity)', text_lower):
        issues.append("Item list/description is missing")

    # 8. Terms & Conditions
    if not re.search(r'(terms|conditions|t&c)', text_lower):
        issues.append("Terms & Conditions are missing")

    # 9. Signature
    if not re.search(r'(signature|authorized by|sign)', text_lower):
        issues.append("Authorized Signature is missing")

    # 10. Address
    if not re.search(r'(address|shipping|billing|ship to|bill to)', text_lower):
        issues.append("Address (Shipping/Billing) is missing")

    # Final decision
    status = "Approved" if len(issues) == 0 else "Rejected"

    return {
        "status": status,
        "issues": issues
    }