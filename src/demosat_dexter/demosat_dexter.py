from tts_dexter.core.dexter import Dexter
from tts_data_utils.core.generic import GenericContainer
from tts_data_utils.multimission.evr import EvrContainer
from tts_data_utils.multimission.eha import EhaContainer
from tts_data_utils.multimission.alarms import AlarmRecordContainer

from tts_data_utils.multimission.expected_lad import ExpectedLadContainer

from demosat_dexter.dispositioners.eha import DemosatBulkLadEhaDispositioner
from demosat_dexter.dispositioners.evrs import DemosatBulkEvrDispositioner
from demosat_dexter.dispositioners.alarms import DemosatAlarmDispositioner
from tts_dexter.core.dispo import DISPO_FORMAT

class DemosatDexter(Dexter):
    def __init__(
        self,
        red_alarmed_chanvals=None,
        yellow_alarmed_chanvals=None,
        warning_fatal_evrs=None,
        lad_chanvals=None
        ):
        super().__init__()        

        self.init_data(AlarmRecordContainer, yellow_alarmed_chanvals, 'Yellow Alarm Summary')
        self.init_data(AlarmRecordContainer, red_alarmed_chanvals, 'Red Alarm Summary')
        self.init_data(EvrContainer, warning_fatal_evrs, 'evrs')
        self.init_data(ExpectedLadContainer, lad_chanvals, 'Expected LAD')

        self.init_dispositioner(DemosatBulkLadEhaDispositioner)
        self.init_dispositioner(DemosatBulkEvrDispositioner)
        self.init_dispositioner(DemosatAlarmDispositioner)