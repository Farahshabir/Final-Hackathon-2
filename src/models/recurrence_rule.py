"""
RecurrenceRule model defining how a task repeats according to the specification requirements.
"""

from datetime import datetime
from enum import Enum
from typing import Optional, Union


class FrequencyEnum(Enum):
    """
    Enumeration for recurrence frequencies.
    """
    DAILY = "Daily"
    WEEKLY = "Weekly"
    MONTHLY = "Monthly"


class EndTypeEnum(Enum):
    """
    Enumeration for end condition types.
    """
    BY_DATE = "By Date"
    AFTER_OCCURRENCES = "After Occurrences"


class EndCondition:
    """
    Defines when a recurring task stops repeating.
    
    Attributes:
        end_type (EndTypeEnum): How the recurrence ends (BY_DATE or AFTER_OCCURRENCES)
        end_value (Union[datetime, int]): Either the end date or number of occurrences depending on end_type
    """
    
    def __init__(self, end_type: EndTypeEnum, end_value: Union[datetime, int]):
        """
        Initializes a new EndCondition instance.
        
        Args:
            end_type (EndTypeEnum): How the recurrence ends (BY_DATE or AFTER_OCCURRENCES)
            end_value (Union[datetime, int]): Either the end date or number of occurrences
            
        Raises:
            ValueError: If end_type or end_value is invalid
        """
        self.end_type = self._validate_end_type(end_type)
        self.end_value = self._validate_end_value(end_type, end_value)
    
    def _validate_end_type(self, end_type: EndTypeEnum) -> EndTypeEnum:
        """Validates the end type according to specification."""
        if not isinstance(end_type, EndTypeEnum):
            raise ValueError(f"End type must be a valid EndTypeEnum value. Got: {end_type}")
        return end_type
    
    def _validate_end_value(self, end_type: EndTypeEnum, end_value: Union[datetime, int]) -> Union[datetime, int]:
        """Validates the end value according to specification."""
        if end_type == EndTypeEnum.BY_DATE:
            if not isinstance(end_value, datetime):
                raise ValueError(f"When end_type is BY_DATE, end_value must be a datetime. Got: {type(end_value)}")
            if end_value < datetime.now():
                raise ValueError(f"End date must be in the future. Provided: {end_value}")
        elif end_type == EndTypeEnum.AFTER_OCCURRENCES:
            if not isinstance(end_value, int) or end_value <= 0:
                raise ValueError(f"When end_type is AFTER_OCCURRENCES, end_value must be a positive integer. Got: {end_value}")
        
        return end_value


class RecurrenceRule:
    """
    Defines how a task repeats according to the specification requirements.
    
    Attributes:
        frequency (FrequencyEnum): How often the task repeats (DAILY, WEEKLY, MONTHLY)
        interval (int): Interval multiplier for the frequency (e.g., every 2 weeks would be WEEKLY with interval 2)
        end_condition (EndCondition): Optional end condition that defines when recurrence stops
    """
    
    def __init__(self, frequency: FrequencyEnum, interval: int = 1, end_condition: Optional[EndCondition] = None):
        """
        Initializes a new RecurrenceRule instance.
        
        Args:
            frequency (FrequencyEnum): How often the task repeats (DAILY, WEEKLY, MONTHLY)
            interval (int): Interval multiplier for the frequency (default: 1)
            end_condition (EndCondition, optional): Optional end condition that defines when recurrence stops
            
        Raises:
            ValueError: If frequency, interval, or end_condition is invalid
        """
        self.frequency = self._validate_frequency(frequency)
        self.interval = self._validate_interval(interval)
        self.end_condition = end_condition
    
    def _validate_frequency(self, frequency: FrequencyEnum) -> FrequencyEnum:
        """Validates the frequency according to specification."""
        if not isinstance(frequency, FrequencyEnum):
            raise ValueError(f"Frequency must be a valid FrequencyEnum value. Got: {frequency}")
        return frequency
    
    def _validate_interval(self, interval: int) -> int:
        """Validates the interval according to specification."""
        if not isinstance(interval, int) or interval <= 0:
            raise ValueError(f"Interval must be a positive integer. Got: {interval}")
        return interval
    
    def to_dict(self) -> dict:
        """Converts the RecurrenceRule to a dictionary representation."""
        result = {
            'frequency': self.frequency.value,
            'interval': self.interval
        }
        
        if self.end_condition:
            result['end_condition'] = {
                'end_type': self.end_condition.end_type.value,
                'end_value': self.end_condition.end_value.isoformat() if isinstance(self.end_condition.end_value, datetime) else self.end_condition.end_value
            }
        
        return result
    
    def __repr__(self) -> str:
        """Returns a string representation of the RecurrenceRule."""
        freq_char = self.frequency.name[0]  # D for Daily, W for Weekly, M for Monthly
        end_info = f", ends: {self.end_condition.end_type.name}" if self.end_condition else ""
        return f"RecurrenceRule({freq_char}x{self.interval}{end_info})"