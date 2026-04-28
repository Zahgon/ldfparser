"""
LIN Frame utilities
"""
import warnings
from typing import Dict, List, Tuple, Union, TYPE_CHECKING

import bitstruct

if TYPE_CHECKING:
    from .signal import LinSignal
    from .encoding import LinSignalEncodingType
    from .schedule import ScheduleTable

class LinFrame():
    # pylint: disable=too-few-public-methods
    """
    LinFrame is a transport layer level object that represents transactions
    between the LinMaster and LinSlaves

    Every frame has a unique identifier `frame_id` or often referred to as protected identifier or
    PID for short.

    :param frame_id: Frame identifier
    :type frame_id: int
    :param name: Name of the frame
    :type name: str
    """

    def __init__(self, frame_id: int, name: str) -> None:
        self.frame_id = frame_id
        self.name = name


class LinUnconditionalFrame(LinFrame):
    """
    LinUnconditionalFrame represents an unconditional frame consisting of signals

    :param frame_id: Frame identifier
    :type frame_id: int
    :param name: Name of the frame
    :type name: str
    :param length: Length of the frame in bytes
    :type length: int
    :param signals: Signals of the frame
    :type signals: Dict[int, LinSignal]
    :param pad_with_zero: If True, pad with zeros during frame encoding. Otherwise, pad with ones.
        Default: True
    :type pad_with_zero: Boolean
    """

    def __init__(self, frame_id: int, name: str, length: int, signals: Dict[int, 'LinSignal'], pad_with_zero: bool = True):
        super().__init__(frame_id, name)
        self.publisher = None
        self.length = length
        self.signal_map = sorted(signals.items(), key=lambda x: x[0])
        self._packer = LinUnconditionalFrame._frame_pattern(self.name, self.length, self.signal_map, pad_with_zero)

    @staticmethod
    def _frame_pattern(
            frame_name: str,
            frame_size: int,
            signals: List[Tuple[int, 'LinSignal']],
            pad_with_zero: bool = True,
    ) -> bitstruct.CompiledFormat:
        """
        Converts a frame layout into a bitstructure formatting string

        Example:
            {
                offset = 0, LinSignal(width=6),
                offset = 8, LinSignal(width=8),
                offset = 16, LinSignal(width=1),
                offset = 17, LinSignal(width=1)
            }

            would yield 'u6p2u8u1u1p6' as the frame pattern given a frame size of 3 bytes

        :param frame_size: The size of the frame in bytes
        :type frame_size: int
        :param signals: List of signals and offsets that represent the frame layout
        :type signals: List[Tuple[int, LinSignal]] where the tuple's first element is the offset
                        and the second element is the signal object
        :param pad_with_zero: If True, pad with zeros during frame encoding. Otherwise, pad with ones.
            Default: True
        :type pad_with_zero: Boolean
        :raises: ValueError if the signals inside the frame would overlap or span outside the frame
        :returns: Bitstruct packer object
        :rtype: bitstruct.CompiledFormat
        """
        pass

    def _get_signal(self, name: str):
        pass

    @staticmethod
    def _flip_bytearray(data: bytearray) -> bytearray:
        pass

    def encode(self,
               data: Dict[str, Union[str, int, float]],
               encoding_types: Dict[str, 'LinSignalEncodingType'] = None) -> bytearray:
        """
        Encodes signal values into the LIN frame content

        Example:
            {
                "MotorSpeed": 1000.0,
                "MotorDirection": "CCW"
            }

        :param data: Mapping of signal names to values, signals that are not supplied will default
                    to their initial values
        :type data: Dict[str, Union[str, int, float]] where each key is a signal name and each
                    value is string for logical value and integer or float for physical values
        :param encoding_types: Mapping of signal names to encoding types
        :type encoding_types: Dict[str, LinSignalEncodingType]

        :raises: ValueError if there's no encoding type and the supplied value cannot be encoded
                 as is (float and string values)
        """
        pass

    def _signal_map_to_message(self, signals: Dict[str, int]) -> List[int]:
        pass

    def _signal_list_to_message(self, signals: List[Union[int, List[int]]]) -> List[int]:
        pass

    def encode_raw(self, data: Union[Dict[str, int], List[int]]) -> bytearray:
        """
        Encodes signal values into the LIN frame content

        Example:
            {
                "MotorSpeed": 1000,
                "MotorDirection": 2
            }

        :param data: Mapping of signal names to values, signals that are not supplied will default
                    to their initial values
        :type data: Dict[str, int] where each key is a signal name and each value is an integer
        :param encoding_types: Mapping of signal names to encoding types
        :type encoding_types: Dict[str, LinSignalEncodingType]
        :returns: LinFrame content
        :rtype: bytearray
        """
        pass

    def decode(self,
               data: bytearray,
               encoding_types: Dict[str, 'LinSignalEncodingType'] = None,
               keep_unit: bool = False) -> Dict[str, Union[str, int, float]]:
        """
        Decodes a LIN frame into the signals that it contains

        Example:
            data = 0xFC 0x38
            frame_layout = u6p2u8u1u1p6

        """
        pass

    def decode_raw(self,
                   data: bytearray) -> Dict[str, int]:
        """
        Decodes a LIN frame into the signals that it contains

        Example:
            data = 0xFC 0x30 0xFF,
            frame_layout = u6p2u1u1p6u8

            would yield the following dictionary {
                'Signal1': 63,
                'Signal2': 1,
                'Signal3': 1,
                'Signal4': 255
            }

        :param data: LinFrame content as a bytearray
        :type data: bytearray
        :returns: mapping of signal names to signal values
        :rtype: Dict[str, int]
        """
        pass

    # These methods are kept for compatibility with versions before 0.11.0

    def raw(self, data: Dict[str, int]) -> bytearray:
        """
        Returns a bytearray (frame content) by using the raw signal values provided

        Deprecated, use 'encode_raw' instead
        """
        pass

    def data(self,
             data: Dict[str, Union[str, int, float]],
             converters: Dict[str, 'LinSignalEncodingType']) -> bytearray:
        """
        Returns a bytearray (frame content) by using the human readable signal values

        Deprecated, use 'encode' instead
        """
        pass

    def parse_raw(self, data: bytearray) -> Dict[str, int]:
        """
        Returns a mapping between Signal names and their raw physical values in the given message

        Deprecated, use 'decode_raw' instead
        """
        pass

    def parse(self,
              data: bytearray,
              converters: Dict[str, 'LinSignalEncodingType']) -> Dict[str, Union[str, int, float]]:
        """
        Returns a mapping between Signal names and their human readable value

        Deprecated, use 'decode' instead
        """
        pass

class LinEventTriggeredFrame(LinFrame):
    # pylint: disable=too-few-public-methods
    """
    LinEventTriggeredFrame is LinFrame in the schedule table that can contain different
    unconditional frames from different nodes
    """

    def __init__(self, frame_id: int, name: str, frames: List[LinUnconditionalFrame],
                 collision_resolving_schedule_table: 'ScheduleTable' = None) -> None:
        super().__init__(frame_id, name)
        self.frames = frames
        self.collision_resolving_schedule_table = collision_resolving_schedule_table

class LinSporadicFrame():
    # pylint: disable=too-few-public-methods

    def __init__(self, name: str, frames: List[LinUnconditionalFrame]) -> None:
        self.name = name
        self.frames = frames
