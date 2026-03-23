import csv
from pathlib import Path
import re
import pdb

from tts_dexter.core.dispo import dispo_method
from tts_dexter.dispositioners.evrs import BulkEvrDispositioner

class DemosatBulkEvrDispositioner(BulkEvrDispositioner):
    CSV_FILEPATH = Path(__file__).parent.joinpath('support_files/evr_autodispositions.csv')
