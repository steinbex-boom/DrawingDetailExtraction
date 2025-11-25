# references
(https://andrescruz.org/posts/finetuning-tess/)
(https://github.com/tesseract-ocr/tesstrain)

# Process

Start by cloning the training repository

`git clone https://github.com/tesseract-ocr/tesstrain.git`

In **git bash not command prompt** run the following command in the tesstrain folder
`make tesseract-langdata`

Then download the english model data

`mkdir -p usr/share/tessdata`
`wget -P usr/share/tessdata https://github.com/tesseract-ocr/tessdata_best/raw/main/eng.traineddata`

Training data is single line screenshots as png files and single line text for each png. These should be named as {name}.png and {name}.gt.txt respectively. These need to be put into 
a single folder and moved into tessdata/data/{three letter language name}-ground-truth

Git bash blows at using a python virtual environment so I had to temporarily modify the system path to include the virtual environment manually to properly run commands:
`export PATH="$PATH:/c/Users/alex.steinberg/Documents/Development/DrawingDetailExtraction/.venv/Scripts"`
Then install the requisite python dependencies with pip:
`pip install -r tessdata/requirements.txt`

At this point you can kick off training with the following command in bash: Note that drw is my language name I've been using. 

`make training MODEL_NAME=drw`
`make training MODEL_NAME=drw START_MODEL=eng FINETUNE_TYPE=Impact`

Then we'll need to copy the resultant #.traineddata file to tesseract's datapath folder mine was in C:\Program Files\Tesseract-OCR\tessdata


# Notes

The batch.nochop.box and eng.NX.exp0.png are training data for unicharacter training. I have yet to be able to make this work but it should provide a router for further and better training. 
It is based on the notes example test\BS03800103_DWG_0A Notes Extraction.png


