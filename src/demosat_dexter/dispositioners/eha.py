import csv
from pathlib import Path
import re
import pdb

from tts_dexter.dispositioners.eha import LadEhaDispositioner

class DemosatBulkLadEhaDispositioner(LadEhaDispositioner):
    CSV_FILEPATH = Path(__file__).parent.joinpath('support_files/eha_autodispositions.csv')
