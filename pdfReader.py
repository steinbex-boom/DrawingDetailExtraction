import pathlib

def readPDF(path: pathlib.Path):
    if scrapeRev(path) and scrapePartNumber(path):
        return True


def scrapeRev(path: pathlib.Path):
    return True

def scrapePartNumber(path: pathlib.Path):
    """
    Opens a PDF file at the given path, renders the first page as an image,
    finds the largest box in the bottom right corner (title block), then
    iterates through the smaller boxes inside it to find the one labeled 'DWG NO'
    and returns the associated value (part number). Returns None if not found.
    """
    import pathlib
    import fitz  # PyMuPDF
    import cv2
    import numpy as np
    import pytesseract

    path = pathlib.Path(path)
    if not path.exists():
        return None

    try:
        # Open PDF and render first page as image
        doc = fitz.open(str(path))
        page = doc.load_page(0)
        pix = page.get_pixmap(dpi=300)
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)

        # Convert to grayscale and threshold
        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        _, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)

        # Find contours (boxes)
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        boxes = [cv2.boundingRect(cnt) for cnt in contours]

        # Find the largest box in the bottom right quarter of the page (title block)
        h, w = gray.shape
        bottom_right_boxes = [
            box for box in boxes
            if box[0] > w // 2 and box[1] > h // 2
        ]
        if not bottom_right_boxes:
            return None
        largest_box = max(bottom_right_boxes, key=lambda b: b[2]*b[3])

        x, y, bw, bh = largest_box
        title_block_img = gray[y:y+bh, x:x+bw]

        # Find inner boxes (smaller boxes inside title block)
        _, tb_thresh = cv2.threshold(title_block_img, 200, 255, cv2.THRESH_BINARY_INV)
        tb_contours, _ = cv2.findContours(tb_thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        tb_boxes = [cv2.boundingRect(cnt) for cnt in tb_contours]

        # Sort boxes top-to-bottom, left-to-right
        tb_boxes = sorted(tb_boxes, key=lambda b: (b[1], b[0]))

        # For each small box, OCR and look for 'DWG NO'
        for bx, by, bw, bh in tb_boxes:
            roi = title_block_img[by:by+bh, bx:bx+bw]
            text = pytesseract.image_to_string(roi, config='--psm 6').strip()
            if "DWG NO" in text.upper():
                # Try to extract the part number (the other bit of text)
                # Assume format: "DWG NO [part number]" or "DWG NO\n[part number]"
                import re
                match = re.search(r"DWG\s*NO[:\s]*([A-Za-z0-9\-\_\.]+)", text, re.IGNORECASE)
                if match:
                    return match.group(1).strip()
                # If not, try to get the next line
                lines = text.splitlines()
                for i, line in enumerate(lines):
                    if "DWG NO" in line.upper() and i+1 < len(lines):
                        candidate = lines[i+1].strip()
                        if candidate and not candidate.upper().startswith("DWG NO"):
                            return candidate
        return None
    except Exception:
        return None