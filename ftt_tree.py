import pathlib
import re
import logging
import tqdm

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

targetFolder = pathlib.Path(r'G:\.shortcut-targets-by-id\1IxwDMd-6QelGJ01e0rsYbVW9r03bNm0i\FTT Released Definition unofficial repository\Sprint Core\Sprint Core Released 20250909')
partFolderRE = re.compile(r'(BS038\d{5})-(.*?)\,(.*?)\,(.*)', flags=re.IGNORECASE)

pdrFiles = []

for moduleFolder in tqdm.tqdm(targetFolder.iterdir(), f"Parsing {targetFolder}"):
    if moduleFolder.name in ['.DS_Store', 'desktop.ini']:
        pass
    else:
        assert moduleFolder.is_dir(), f"Module folder {moduleFolder} is not a directory"
        for drawingFolder in moduleFolder.iterdir():
            res = partFolderRE.match(drawingFolder.name)
            if res:
                partNumber = res.group(1)
                logger.debug(partNumber)
                partDocRE = re.compile(f'{partNumber}(?:-..?)?_(..)$', flags=re.IGNORECASE)
                drawingDocRE = re.compile(f'{partNumber}(?:-..)?_(DWG_..|.._DWG)', flags=re.IGNORECASE)
                pdrDocRE = re.compile(f'PDR(?: |_).*', flags=re.IGNORECASE)
                dcrDocRE = re.compile(f'DCR(?: |_).*', flags=re.IGNORECASE)
                assert drawingFolder.is_dir(), f"Drawing folder {drawingFolder} is not a directory"
                for fn in drawingFolder.iterdir():
                    if fn.is_dir():
                        if fn.name not in ['Archive', 'Obsolete']:
                            logging.exception(f"Weird folder found under {partNumber}, {fn.relative_to(targetFolder)}")
                    elif partDocRE.match(fn.stem): # 3d Part documentation
                        if fn.suffix == '.stp':
                            logger.debug(f'\tSTEP: {fn.name}')
                        elif fn.suffix == '.prt':
                            logger.debug(f'\tNX Part: {fn.name}')
                        elif fn.suffix == '.log':
                            logger.debug(f'\tFDT LOG: {fn.name}')
                        else:
                            logger.error(f'-UNKNOWN PART TYPE - {fn.name}')
                    elif drawingDocRE.match(fn.stem): # 2d Drawing documentation
                        if fn.suffix == '.pdf':
                            logger.debug(f'\tPDF: {fn.name}')
                        elif fn.suffix == '.prt':
                            logger.debug(f'\tNX Drawing: {fn.name}')
                        else:
                            logger.error(f'- UNKNOWN DRAWING -{fn.name}')
                    # FTT Change management documentation
                    elif pdrDocRE.match(fn.stem): # Release document
                        logger.debug(f'\tPDR: {fn.name}')
                    elif dcrDocRE.match(fn.stem): # Change request document
                        logger.debug(f'\tDCR: {fn.name}')
                        pdrFiles.append(fn)                    
                    else:
                        if fn.name in ['.DS_Store', 'desktop.ini', 'thumbs.db', 'Thumbs.db']:
                            pass
                        else:
                            logger.error(f"I don't know what to do with this file: {fn.name}")
                pass
            # TODO: Add support for BS03800243-01-02_0A.stp and _ASSEMBLY files BS03800249-01-02_0A.stp
with open('pdrFiles.txt', 'w') as output:
    for fn in pdrFiles:
        output.write(str(fn.absolute()) + '\n')

print(f"Donezo, found {len(pdrFiles)} PDR files")