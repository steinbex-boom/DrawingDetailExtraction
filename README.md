# Overview

This library is intended to extract metadata from the ftt drawings that will be useful for loading the files into CAD with good metadata

There are two main files:
* pdfReader.py - This file has functions to take a drawing path and extract the part number, revision, and material. Material is extracted via OCR
* FTT_PDR.py - Reads the actual text found in FTT's PDR documents. It doesn't yet capture the approval chain as it didn't seem helpful. 



# Environment setup
In the windows command line run:

`py -V:3.13 -m venv .venv`

`.venv\Scripts\activate.bat`

`pip install -r requirements.txt`

## Install tesseract
 
 Install tesseract for OCR work. I found this installer for windows: https://github.com/UB-Mannheim/tesseract/wiki

## Add the trained data
Copy the drw.traineddata file into your tesseract install folder. Mine was C:\Program Files\Tesseract-OCR\tessdata

# Run the tests in the test folder. 

## test_pdfReader.py
As of writing test_scrapeRev and test_scrapePartNumber are passing. The scrapeMaterial is passing but isn't useful yet as it compares nothing...  The OCR results are imperfect and need to be post processed as discussed in the todo in pdfReader.py

## test_FTT_PDR.py
These tests are both passing. 


---

# Freezing the environment

`pip freeze > requirements.txt`
