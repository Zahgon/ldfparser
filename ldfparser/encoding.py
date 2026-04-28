"""
Contains classes that are used to encode and decode Lin Signals.

Signal encoding is specified in the LIN 2.1 Specification, section 9.2.6.1
"""
from typing import List, Union, Any, TYPE_CHECKING

if TYPE_CHECKING:
    from .signal import LinSignal

class ValueConverter():
    """
    Value converter is used to convert Lin signal values from and into
    their human readable form
    """

    def encode(self, value: Any, signal: 'LinSignal') -> Union[int, List[int]]:
        """
        Converts the human readable value into the raw bytes that will be sent
        """
        raise NotImplementedError()

    def decode(self, value: Union[int, List[int]], signal: 'LinSignal', keep_unit: bool = False) -> Any:
        """
        Converts the received raw bytes into the human readable form
        """
        raise NotImplementedError()

class PhysicalValue(ValueConverter):
    """
    Value converter for physical values

    A physical value encoder converts a range of values into a different range of values.

    :Example:

    `PhysicalValue(phy_min=0, phy_max=100, scale=50, offset=400, unit='rpm')` maps signal values
    from 0-100 into a range of 400 - 5400 rpm.
    """

    def __init__(self, phy_min: int, phy_max: int, scale: float, offset: float, unit: str = None):
        # pylint: disable=too-many-arguments
        self.phy_min = phy_min
        self.phy_max = phy_max
        self.scale = scale
        self.offset = offset
        self.unit = unit

    def encode(self, value: Union[str, int, float], signal: 'LinSignal') -> int:
        pass

    def decode(self, value: int, signal: 'LinSignal', keep_unit: bool = False) -> float:
        pass

class LogicalValue(ValueConverter):
    """
    Value converter for logical values

    A logical value encoder converts a particular value into another value.

    :Example:

    `LogicalValue(phy_value=0, unit='off')` maps the signal value `0` into `'off'`

    `LogicalValue(phy_value=1, unit='on')` maps the signal value `1` into `'on'`
    """

    def __init__(self, phy_value: int, info: str = None):
        self.phy_value = phy_value
        self.info = info

    def encode(self, value: Union[str, int], signal: 'LinSignal') -> int:
        pass

    def decode(self, value: int, signal: 'LinSignal', keep_unit: bool = False) -> Union[str, int]:
        pass

class BCDValue(ValueConverter):
    """
    Value converter for Binary Coded Decimal values
    """

    def encode(self, value: int, signal: 'LinSignal') -> List[int]:
        pass

    def decode(self, value: List[int], signal: 'LinSignal', keep_unit: bool = False) -> int:
        pass

class ASCIIValue(ValueConverter):
    """
    Value converter for ASCII values
    """

    def encode(self, value: str, signal: 'LinSignal') -> List[int]:
        pass

    def decode(self, value: List[int], signal: 'LinSignal', keep_unit: bool = False) -> str:
        pass

class LinSignalEncodingType():
    """
    LinSignalEncodingType is used to encode and decode LIN signals

    An encoding type contains multiple value converters.

    :param name: Signal encoding type name
    :type name: `str`
    :param converters: Value converters in the encoding type
    :type converters: `List[ValueConverter]`

    :Example:

    ```
    LinSignalEncodingType(name="MotorSpeed",
                  [
                    LogicalValue(phy_value=0, info='off')
                    PhysicalValue(phy_min=1, phy_max=254, scale=10, offset=100, unit='rpm')
                    LogicalValue(phy_value=255, info='error')
                  ])
    ```
    """

    def __init__(self, name: str, converters: List[ValueConverter]):
        self.name: str = name
        self._converters: List[ValueConverter] = converters
        self._signals: List['LinSignal'] = []

    def encode(self, value: Union[str, int, float], signal: 'LinSignal') -> int:
        """
        Encodes the given value into the physical value
        """
        pass

    def decode(self, value: int, signal: 'LinSignal', keep_unit: bool = False) -> Union[str, int, float]:
        """
        Decodes the given physical value into the signal value
        """
        pass

    def get_converters(self) -> List[ValueConverter]:
        pass

    def get_signals(self) -> List['LinSignal']:
        pass
