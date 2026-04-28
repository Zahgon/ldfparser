import os
import warnings
from typing import Any, Dict, List
from lark import Lark

from .diagnostics import LIN_MASTER_REQUEST_FRAME_ID, LIN_SLAVE_RESPONSE_FRAME_ID, LinDiagnosticFrame, LinDiagnosticRequest, LinDiagnosticResponse
from .schedule import AssignFrameIdEntry, AssignFrameIdRangeEntry, AssignNadEntry, ConditionalChangeNadEntry, DataDumpEntry, FreeFormatEntry, MasterRequestEntry, SaveConfigurationEntry, ScheduleTable, SlaveResponseEntry, UnassignFrameIdEntry, LinFrameEntry

from .frame import LinEventTriggeredFrame, LinSporadicFrame, LinUnconditionalFrame
from .signal import LinSignal
from .encoding import ASCIIValue, BCDValue, LinSignalEncodingType, LogicalValue, PhysicalValue, ValueConverter
from .lin import LIN_VERSION_2_0, LIN_VERSION_2_1, J2602Version, parse_lin_version
from .node import LinMaster, LinProductId, LinSlave
from .ldf import LDF
from .grammar import LdfTransformer

def parse_ldf_to_dict(path: str, capture_comments: bool = False, encoding: str = None) -> Dict:
    """
    Parses an LDF file into a Python dictionary.

    :param path: Path to the LDF file
    :type path: str
    :param encoding: File encoding, for example 'UTF-8'
    :type encoding: str
    """
    pass

def parseLDFtoDict(path: str, captureComments: bool = False, encoding: str = None) -> Dict:
    # pylint: disable=invalid-name
    """
    Deprecated, use `parse_ldf_to_dict` instead

    This method will be removed in 1.0.0
    """
    pass

def parse_ldf(path: str, capture_comments: bool = False, encoding: str = None, pad_with_zero: bool = True) -> LDF:
    """
    Parses an LDF file into an object

    :param path: Path to the LDF file
    :type path: str
    :param encoding: File encoding, for example 'UTF-8'
    :type encoding: str
    :param pad_with_zero: If True, pad with zeros during frame encoding. Otherwise, pad with ones.
        Default: True
    :type pad_with_zero: Boolean
    """
    pass

def parseLDF(path: str, captureComments: bool = False, encoding: str = None) -> LDF:
    # pylint: disable=invalid-name
    """
    Deprecated, use `parse_ldf` instead, this method will be removed in 1.0.0
    """
    pass

def _populate_ldf_header(json: dict, ldf: LDF):
    pass

def _populate_ldf_signals(json: dict, ldf: LDF):
    pass

def _populate_ldf_frames(json: dict, ldf: LDF):
    pass

def _populate_ldf_event_triggered_frames(json: dict, ldf: LDF):
    pass

def _populate_ldf_sporadic_frames(json: dict, ldf: LDF):
    pass

def _populate_ldf_nodes(json: dict, ldf: LDF):
    pass

def _create_ldf2x_node(node: dict, language_version: float):
    pass

def _populate_diagnostic_signals(json: dict, ldf: LDF):
    pass

def _populate_diagnostic_frames(json: dict, ldf: LDF):
    pass

def _create_schedule_table_entry(json: dict, ldf: LDF):  # noqa: C901
    pass

def _populate_schedule_tables(json: dict, ldf: LDF):
    pass

def _link_ldf_signals(json: dict, ldf: LDF):  # noqa: C901
    pass

def _link_ldf_frames(json: dict, ldf: LDF):
    pass

def _link_ldf_schedule_table(json: dict, ldf: LDF):
    pass

def _populate_ldf_encoding_types(json: dict, ldf: LDF):
    pass

def _convert_encoding_value(json: dict) -> ValueConverter:
    pass

def _require_key(value: dict, key: str, msg: str) -> Any:
    pass
