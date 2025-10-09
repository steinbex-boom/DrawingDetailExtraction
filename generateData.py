import pathlib
import re

targetFolder = pathlib.Path(r'TesseractTraining\tesstrain\data\drw-ground-truth')
for i, fn in enumerate(targetFolder.iterdir()):
    if re.match(r'Screenshot \d+-\d\d-\d\d \d+.png', fn.name):
        i += 17
        fn.rename(targetFolder / f"Screenshot_{i}.png")
        newFn = pathlib.Path(f"Screenshot_{i}.gt.txt")
        newFn.write_text('')

