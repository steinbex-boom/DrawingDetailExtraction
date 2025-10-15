import pathlib
import re
import pymupdf


def readPDF(path:pathlib.Path):
    doc = pymupdf.open(path)
    return doc

def readPDFpageAsText(page:pymupdf.Page, pageDPI: int = 300):
    tp = page.get_textpage_ocr(flags=pymupdf.TEXT_PRESERVE_WHITESPACE, dpi=pageDPI, full=True, language='eng+drw')
    pageText = page.get_text(textpage=tp)
    return pageText

def scrapeMaterial(path: pathlib.Path, dpi: int = 300):
    """
    Scrapes the material from the PDF. This does not pre process the pdf and has a higher error rate.
    """
    # TODO: Add functionality to attempt to match the scraped material to a known material list for more useful results. Use materials.csv for this
    doc = readPDF(path)
    page = doc[0]
    return readMaterialFromPage(page, dpi=dpi)

def scrapeMaterial_filtered(path:pathlib.Path, dpi: int = 300, lineWidth: int = 2):
    """
    Scrapes the material from the PDF. This preprocesseses the pdf to improve the accuracy of the OCR by thinning the lines.
    """
    doc = readPDF(path)
    redraw_vector_data(doc, 0, 1, lineWidth=lineWidth)
    redrawnPage = doc[1]
    return readMaterialFromPage(redrawnPage, dpi=dpi)


def readMaterialFromPage(page:pymupdf.Page, dpi: int = 300):
    """
    Reads the material from the page. This is the business end of the function for scraping material.
    """
    pageText = readPDFpageAsText(page, pageDPI=dpi)
    materialRes = re.search(r'Material\s*:\s*(.*?)\.', pageText.replace('\n', ' '), flags=re.IGNORECASE)
    if materialRes:
        material = materialRes.group(1)
    else:
        material = None
    return material


def scrapeRev(path: pathlib.Path):
    """
    Scrapes the revision from the path.
    """
    res = re.match(r'(BS038\d{5})_(?:(?:\d?(\w{0,1})_DWG)|(?:DWG_\d?(\w{0,1})))', path.stem)
    if res:
        if res.group(3) is not None:
            rev = res.group(3)
        else:
            rev = res.group(2)
    else:
        rev = None
    return rev

def scrapePartNumber(path: pathlib.Path):
    """
    Scrapes the part number from the path.
    """
    res = re.match(r'(BS038\d{5})_(?:(?:\d?(\w{0,1})_DWG)|(?:DWG_\d?(\w{0,1})))', path.stem)
    if res:
        partNumber = res.group(1)
    else:
        partNumber = None
    return partNumber

def renderPath(shape, path, color, lineWidth=3, lineDisable=False, curveDisable=False):
    """
    Renders the path to the shape. This is a helper function for redraw_vector_data that allows
    the vector data in the pdf to be rendered with different line widths and colors. 
    """
    for item in path['items']:
        if item[0] == 'qu':
            shape.draw_quad(item[1])
        elif item[0] == 'l' and not lineDisable:
            shape.draw_line(item[1], item[2])
        elif item[0] == 'c' and not curveDisable:
            shape.draw_bezier(item[1], item[2], item[3], item[4])

    shape.finish(
        fill=(0,0,0),  # fill color
        color=color,  # line color
        dashes=path["dashes"],  # line dashing
        even_odd=path.get("even_odd", True),  # control color of overlaps
        closePath=path["closePath"],  # whether to connect last and first point
        lineJoin=0,  # how line joins should look like
        lineCap=0,  # how line ends should look like
        width=lineWidth,  # line width
        stroke_opacity=1,  # same value for both
        fill_opacity=0,  # opacity parameters
        )
    
def redraw_vector_data(doc, inputPageNumber, outputPageNumber, color=(0,0,0), lineWidth=6):
    """
    Redraws the vector data on the page to another page for filtered data processing. It does not save the new page
    but it does allow for further processing of the raster data. 
    """
    page = doc[inputPageNumber]
    vectorData = page.get_drawings()
    doc.new_page(outputPageNumber, width=page.rect.width, height=page.rect.height)
    outpage = doc[outputPageNumber]
    
    shape = outpage.new_shape()
    # print(len(vectorData))
    for path in vectorData:
        renderPath(shape, path, color, lineWidth)
    shape.commit()
    return outpage

