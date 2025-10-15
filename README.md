# Environment setup
In the windows command line run:

`py -V:3.13 -m venv .venv`

`.venv\Scripts\activate.bat`

`pip install -r requirements.txt`

# Install tesseract
 
 Install tesseract for OCR work. I found this installer for windows: https://github.com/UB-Mannheim/tesseract/wiki

Copy the drw.traineddata file into your tesseract install folder. Mine was C:\Program Files\Tesseract-OCR\tessdata

# Run the tests in the test folder. 

As of writing test_scrapeRev and test_scrapePartNumber are passing. The scrapeMaterial is passing but isn't useful yet as it compares nothing...  The OCR results are imperfect and need to be post processed as discussed in the todo in pdfReader.py

---

# Freezing the environment

`pip freeze > requirements.txt`
