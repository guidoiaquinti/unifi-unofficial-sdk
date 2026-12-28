# Code generated from the official UniFi Protect API v7.4.119. DO NOT EDIT.
from __future__ import annotations

from enum import Enum
from typing import Any, Union

from ...core import Download, Model, UnknownVariant
from ...core.model import UNSET, Unset, decode_variant, list_of, map_of, open_enum

API_VERSION = "v7.4.119"


class AlarmHubBatteryConnectedEvent(Model):
    """AlarmHubBatteryConnectedEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "alarmHubBatteryConnected",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class AlarmHubBatteryLowEvent(Model):
    """AlarmHubBatteryLowEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "alarmHubBatteryLow",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class AlarmHubButtonPressEvent(Model):
    """AlarmHubButtonPressEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        metadata: AlarmHubButtonPressEventMetadata | Unset = UNSET,
        model_key: str = "event",
        type: str = "alarmHubButtonPress",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> AlarmHubButtonPressEventMetadata | None:
        return self._optional("metadata", AlarmHubButtonPressEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class AlarmHubButtonPressEventMetadata(Model):
    """AlarmHubButtonPressEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        alarm_type: AlarmHubButtonPressEventMetadataAlarmType,
        button: AlarmHubButtonPressEventMetadataButton,
        device_id: AlarmHubButtonPressEventMetadataDeviceId,
        device_name: AlarmHubButtonPressEventMetadataDeviceName,
        pin: AlarmHubButtonPressEventMetadataPin,
        status: AlarmHubButtonPressEventMetadataStatus,
    ) -> None:
        super().__init__(
            {
                "alarmType": alarm_type,
                "button": button,
                "deviceId": device_id,
                "deviceName": device_name,
                "pin": pin,
                "status": status,
            }
        )

    @property
    def alarm_type(self) -> AlarmHubButtonPressEventMetadataAlarmType:
        return self._required("alarmType", AlarmHubButtonPressEventMetadataAlarmType.from_raw)

    @property
    def button(self) -> AlarmHubButtonPressEventMetadataButton:
        return self._required("button", AlarmHubButtonPressEventMetadataButton.from_raw)

    @property
    def device_id(self) -> AlarmHubButtonPressEventMetadataDeviceId:
        return self._required("deviceId", AlarmHubButtonPressEventMetadataDeviceId.from_raw)

    @property
    def device_name(self) -> AlarmHubButtonPressEventMetadataDeviceName:
        return self._required("deviceName", AlarmHubButtonPressEventMetadataDeviceName.from_raw)

    @property
    def pin(self) -> AlarmHubButtonPressEventMetadataPin:
        return self._required("pin", AlarmHubButtonPressEventMetadataPin.from_raw)

    @property
    def status(self) -> AlarmHubButtonPressEventMetadataStatus:
        return self._required("status", AlarmHubButtonPressEventMetadataStatus.from_raw)


class AlarmHubButtonPressEventMetadataAlarmType(Model):
    """AlarmHubButtonPressEventMetadataAlarmType object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: AlarmHubButtonPressEventMetadataAlarmTypeText | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> AlarmHubButtonPressEventMetadataAlarmTypeText | str:
        return self._required("text", open_enum(AlarmHubButtonPressEventMetadataAlarmTypeText))


class AlarmHubButtonPressEventMetadataAlarmTypeText(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SMOKE = "smoke"
    CO = "CO"
    GLASS_BREAK = "glassBreak"
    SENSOR_BUTTON_PRESS = "sensorButtonPress"
    TAMPER = "tamper"
    SHORT = "short"
    CUT = "cut"


class AlarmHubButtonPressEventMetadataButton(Model):
    """AlarmHubButtonPressEventMetadataButton object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: AlarmHubButtonPressEventMetadataButtonText | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> AlarmHubButtonPressEventMetadataButtonText | str:
        return self._required("text", open_enum(AlarmHubButtonPressEventMetadataButtonText))


class AlarmHubButtonPressEventMetadataButtonText(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    FUNCTION = "function"
    ALARM_HUB_BUTTON = "alarmHubButton"
    ARM = "arm"
    DISARM = "disarm"
    NIGHT = "night"
    PANIC = "panic"
    LEFT = "left"
    RIGHT = "right"
    INPUT1 = "input1"
    INPUT2 = "input2"
    MAIN = "main"


class AlarmHubButtonPressEventMetadataDeviceId(Model):
    """AlarmHubButtonPressEventMetadataDeviceId object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubButtonPressEventMetadataDeviceName(Model):
    """AlarmHubButtonPressEventMetadataDeviceName object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubButtonPressEventMetadataPin(Model):
    """AlarmHubButtonPressEventMetadataPin object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubButtonPressEventMetadataStatus(Model):
    """AlarmHubButtonPressEventMetadataStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubDeviceTamperEvent(Model):
    """AlarmHubDeviceTamperEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        metadata: AlarmHubDeviceTamperEventMetadata | Unset = UNSET,
        model_key: str = "event",
        type: str = "alarmHubDeviceTamper",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> AlarmHubDeviceTamperEventMetadata | None:
        return self._optional("metadata", AlarmHubDeviceTamperEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class AlarmHubDeviceTamperEventMetadata(Model):
    """AlarmHubDeviceTamperEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device_id: AlarmHubDeviceTamperEventMetadataDeviceId,
        status: AlarmHubDeviceTamperEventMetadataStatus,
        device_name: AlarmHubDeviceTamperEventMetadataDeviceName | Unset = UNSET,
        user_name: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "deviceId": device_id,
                "deviceName": device_name,
                "status": status,
                "userName": user_name,
            }
        )

    @property
    def device_id(self) -> AlarmHubDeviceTamperEventMetadataDeviceId:
        return self._required("deviceId", AlarmHubDeviceTamperEventMetadataDeviceId.from_raw)

    @property
    def device_name(self) -> AlarmHubDeviceTamperEventMetadataDeviceName | None:
        return self._optional("deviceName", AlarmHubDeviceTamperEventMetadataDeviceName.from_raw)

    @property
    def status(self) -> AlarmHubDeviceTamperEventMetadataStatus:
        return self._required("status", AlarmHubDeviceTamperEventMetadataStatus.from_raw)

    @property
    def user_name(self) -> str | None:
        return self._optional("userName")


class AlarmHubDeviceTamperEventMetadataDeviceId(Model):
    """AlarmHubDeviceTamperEventMetadataDeviceId object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubDeviceTamperEventMetadataDeviceName(Model):
    """AlarmHubDeviceTamperEventMetadataDeviceName object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubDeviceTamperEventMetadataStatus(Model):
    """AlarmHubDeviceTamperEventMetadataStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: AlarmHubDeviceTamperEventMetadataStatusText | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> AlarmHubDeviceTamperEventMetadataStatusText | str:
        return self._required("text", open_enum(AlarmHubDeviceTamperEventMetadataStatusText))


class AlarmHubDeviceTamperEventMetadataStatusText(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    TAMPERED = "tampered"
    RESTORED = "restored"


class AlarmHubEntryClosedEvent(Model):
    """AlarmHubEntryClosedEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        metadata: AlarmHubEntryClosedEventMetadata | Unset = UNSET,
        model_key: str = "event",
        type: str = "alarmHubEntryClosed",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> AlarmHubEntryClosedEventMetadata | None:
        return self._optional("metadata", AlarmHubEntryClosedEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class AlarmHubEntryClosedEventMetadata(Model):
    """AlarmHubEntryClosedEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device_id: AlarmHubEntryClosedEventMetadataDeviceId,
        device_name: AlarmHubEntryClosedEventMetadataDeviceName,
        pin: AlarmHubEntryClosedEventMetadataPin,
        status: AlarmHubEntryClosedEventMetadataStatus,
    ) -> None:
        super().__init__(
            {
                "deviceId": device_id,
                "deviceName": device_name,
                "pin": pin,
                "status": status,
            }
        )

    @property
    def device_id(self) -> AlarmHubEntryClosedEventMetadataDeviceId:
        return self._required("deviceId", AlarmHubEntryClosedEventMetadataDeviceId.from_raw)

    @property
    def device_name(self) -> AlarmHubEntryClosedEventMetadataDeviceName:
        return self._required("deviceName", AlarmHubEntryClosedEventMetadataDeviceName.from_raw)

    @property
    def pin(self) -> AlarmHubEntryClosedEventMetadataPin:
        return self._required("pin", AlarmHubEntryClosedEventMetadataPin.from_raw)

    @property
    def status(self) -> AlarmHubEntryClosedEventMetadataStatus:
        return self._required("status", AlarmHubEntryClosedEventMetadataStatus.from_raw)


class AlarmHubEntryClosedEventMetadataDeviceId(Model):
    """AlarmHubEntryClosedEventMetadataDeviceId object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubEntryClosedEventMetadataDeviceName(Model):
    """AlarmHubEntryClosedEventMetadataDeviceName object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubEntryClosedEventMetadataPin(Model):
    """AlarmHubEntryClosedEventMetadataPin object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubEntryClosedEventMetadataStatus(Model):
    """AlarmHubEntryClosedEventMetadataStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubEntryOpenedEvent(Model):
    """AlarmHubEntryOpenedEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        metadata: AlarmHubEntryOpenedEventMetadata | Unset = UNSET,
        model_key: str = "event",
        type: str = "alarmHubEntryOpened",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> AlarmHubEntryOpenedEventMetadata | None:
        return self._optional("metadata", AlarmHubEntryOpenedEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class AlarmHubEntryOpenedEventMetadata(Model):
    """AlarmHubEntryOpenedEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device_id: AlarmHubEntryOpenedEventMetadataDeviceId,
        device_name: AlarmHubEntryOpenedEventMetadataDeviceName,
        pin: AlarmHubEntryOpenedEventMetadataPin,
        status: AlarmHubEntryOpenedEventMetadataStatus,
    ) -> None:
        super().__init__(
            {
                "deviceId": device_id,
                "deviceName": device_name,
                "pin": pin,
                "status": status,
            }
        )

    @property
    def device_id(self) -> AlarmHubEntryOpenedEventMetadataDeviceId:
        return self._required("deviceId", AlarmHubEntryOpenedEventMetadataDeviceId.from_raw)

    @property
    def device_name(self) -> AlarmHubEntryOpenedEventMetadataDeviceName:
        return self._required("deviceName", AlarmHubEntryOpenedEventMetadataDeviceName.from_raw)

    @property
    def pin(self) -> AlarmHubEntryOpenedEventMetadataPin:
        return self._required("pin", AlarmHubEntryOpenedEventMetadataPin.from_raw)

    @property
    def status(self) -> AlarmHubEntryOpenedEventMetadataStatus:
        return self._required("status", AlarmHubEntryOpenedEventMetadataStatus.from_raw)


class AlarmHubEntryOpenedEventMetadataDeviceId(Model):
    """AlarmHubEntryOpenedEventMetadataDeviceId object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubEntryOpenedEventMetadataDeviceName(Model):
    """AlarmHubEntryOpenedEventMetadataDeviceName object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubEntryOpenedEventMetadataPin(Model):
    """AlarmHubEntryOpenedEventMetadataPin object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubEntryOpenedEventMetadataStatus(Model):
    """AlarmHubEntryOpenedEventMetadataStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubGlassBreakEvent(Model):
    """AlarmHubGlassBreakEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        metadata: AlarmHubGlassBreakEventMetadata | Unset = UNSET,
        model_key: str = "event",
        type: str = "alarmHubGlassBreak",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> AlarmHubGlassBreakEventMetadata | None:
        return self._optional("metadata", AlarmHubGlassBreakEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class AlarmHubGlassBreakEventMetadata(Model):
    """AlarmHubGlassBreakEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        alarm_type: AlarmHubGlassBreakEventMetadataAlarmType,
        device_id: AlarmHubGlassBreakEventMetadataDeviceId,
        device_name: AlarmHubGlassBreakEventMetadataDeviceName,
        pin: AlarmHubGlassBreakEventMetadataPin,
        status: AlarmHubGlassBreakEventMetadataStatus,
    ) -> None:
        super().__init__(
            {
                "alarmType": alarm_type,
                "deviceId": device_id,
                "deviceName": device_name,
                "pin": pin,
                "status": status,
            }
        )

    @property
    def alarm_type(self) -> AlarmHubGlassBreakEventMetadataAlarmType:
        return self._required("alarmType", AlarmHubGlassBreakEventMetadataAlarmType.from_raw)

    @property
    def device_id(self) -> AlarmHubGlassBreakEventMetadataDeviceId:
        return self._required("deviceId", AlarmHubGlassBreakEventMetadataDeviceId.from_raw)

    @property
    def device_name(self) -> AlarmHubGlassBreakEventMetadataDeviceName:
        return self._required("deviceName", AlarmHubGlassBreakEventMetadataDeviceName.from_raw)

    @property
    def pin(self) -> AlarmHubGlassBreakEventMetadataPin:
        return self._required("pin", AlarmHubGlassBreakEventMetadataPin.from_raw)

    @property
    def status(self) -> AlarmHubGlassBreakEventMetadataStatus:
        return self._required("status", AlarmHubGlassBreakEventMetadataStatus.from_raw)


class AlarmHubGlassBreakEventMetadataAlarmType(Model):
    """AlarmHubGlassBreakEventMetadataAlarmType object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: AlarmHubGlassBreakEventMetadataAlarmTypeText | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> AlarmHubGlassBreakEventMetadataAlarmTypeText | str:
        return self._required("text", open_enum(AlarmHubGlassBreakEventMetadataAlarmTypeText))


class AlarmHubGlassBreakEventMetadataAlarmTypeText(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SMOKE = "smoke"
    CO = "CO"
    GLASS_BREAK = "glassBreak"
    SENSOR_BUTTON_PRESS = "sensorButtonPress"
    TAMPER = "tamper"
    SHORT = "short"
    CUT = "cut"


class AlarmHubGlassBreakEventMetadataDeviceId(Model):
    """AlarmHubGlassBreakEventMetadataDeviceId object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubGlassBreakEventMetadataDeviceName(Model):
    """AlarmHubGlassBreakEventMetadataDeviceName object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubGlassBreakEventMetadataPin(Model):
    """AlarmHubGlassBreakEventMetadataPin object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubGlassBreakEventMetadataStatus(Model):
    """AlarmHubGlassBreakEventMetadataStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubMotionEvent(Model):
    """AlarmHubMotionEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        metadata: AlarmHubMotionEventMetadata | Unset = UNSET,
        model_key: str = "event",
        type: str = "alarmHubMotion",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> AlarmHubMotionEventMetadata | None:
        return self._optional("metadata", AlarmHubMotionEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class AlarmHubMotionEventMetadata(Model):
    """AlarmHubMotionEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device_id: AlarmHubMotionEventMetadataDeviceId,
        device_name: AlarmHubMotionEventMetadataDeviceName,
        pin: AlarmHubMotionEventMetadataPin,
        status: AlarmHubMotionEventMetadataStatus,
    ) -> None:
        super().__init__(
            {
                "deviceId": device_id,
                "deviceName": device_name,
                "pin": pin,
                "status": status,
            }
        )

    @property
    def device_id(self) -> AlarmHubMotionEventMetadataDeviceId:
        return self._required("deviceId", AlarmHubMotionEventMetadataDeviceId.from_raw)

    @property
    def device_name(self) -> AlarmHubMotionEventMetadataDeviceName:
        return self._required("deviceName", AlarmHubMotionEventMetadataDeviceName.from_raw)

    @property
    def pin(self) -> AlarmHubMotionEventMetadataPin:
        return self._required("pin", AlarmHubMotionEventMetadataPin.from_raw)

    @property
    def status(self) -> AlarmHubMotionEventMetadataStatus:
        return self._required("status", AlarmHubMotionEventMetadataStatus.from_raw)


class AlarmHubMotionEventMetadataDeviceId(Model):
    """AlarmHubMotionEventMetadataDeviceId object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubMotionEventMetadataDeviceName(Model):
    """AlarmHubMotionEventMetadataDeviceName object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubMotionEventMetadataPin(Model):
    """AlarmHubMotionEventMetadataPin object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubMotionEventMetadataStatus(Model):
    """AlarmHubMotionEventMetadataStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubRelaySwitchedEvent(Model):
    """AlarmHubRelaySwitchedEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "alarmHubRelaySwitched",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class AlarmHubSmokeEvent(Model):
    """AlarmHubSmokeEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        metadata: AlarmHubSmokeEventMetadata | Unset = UNSET,
        model_key: str = "event",
        type: str = "alarmHubSmoke",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> AlarmHubSmokeEventMetadata | None:
        return self._optional("metadata", AlarmHubSmokeEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class AlarmHubSmokeEventMetadata(Model):
    """AlarmHubSmokeEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        alarm_type: AlarmHubSmokeEventMetadataAlarmType,
        device_id: AlarmHubSmokeEventMetadataDeviceId,
        device_name: AlarmHubSmokeEventMetadataDeviceName,
        pin: AlarmHubSmokeEventMetadataPin,
        status: AlarmHubSmokeEventMetadataStatus,
    ) -> None:
        super().__init__(
            {
                "alarmType": alarm_type,
                "deviceId": device_id,
                "deviceName": device_name,
                "pin": pin,
                "status": status,
            }
        )

    @property
    def alarm_type(self) -> AlarmHubSmokeEventMetadataAlarmType:
        return self._required("alarmType", AlarmHubSmokeEventMetadataAlarmType.from_raw)

    @property
    def device_id(self) -> AlarmHubSmokeEventMetadataDeviceId:
        return self._required("deviceId", AlarmHubSmokeEventMetadataDeviceId.from_raw)

    @property
    def device_name(self) -> AlarmHubSmokeEventMetadataDeviceName:
        return self._required("deviceName", AlarmHubSmokeEventMetadataDeviceName.from_raw)

    @property
    def pin(self) -> AlarmHubSmokeEventMetadataPin:
        return self._required("pin", AlarmHubSmokeEventMetadataPin.from_raw)

    @property
    def status(self) -> AlarmHubSmokeEventMetadataStatus:
        return self._required("status", AlarmHubSmokeEventMetadataStatus.from_raw)


class AlarmHubSmokeEventMetadataAlarmType(Model):
    """AlarmHubSmokeEventMetadataAlarmType object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: AlarmHubSmokeEventMetadataAlarmTypeText | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> AlarmHubSmokeEventMetadataAlarmTypeText | str:
        return self._required("text", open_enum(AlarmHubSmokeEventMetadataAlarmTypeText))


class AlarmHubSmokeEventMetadataAlarmTypeText(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SMOKE = "smoke"
    CO = "CO"
    GLASS_BREAK = "glassBreak"
    SENSOR_BUTTON_PRESS = "sensorButtonPress"
    TAMPER = "tamper"
    SHORT = "short"
    CUT = "cut"


class AlarmHubSmokeEventMetadataDeviceId(Model):
    """AlarmHubSmokeEventMetadataDeviceId object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubSmokeEventMetadataDeviceName(Model):
    """AlarmHubSmokeEventMetadataDeviceName object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubSmokeEventMetadataPin(Model):
    """AlarmHubSmokeEventMetadataPin object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubSmokeEventMetadataStatus(Model):
    """AlarmHubSmokeEventMetadataStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubStatus(Model):
    """AlarmHubStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        armed: AlarmHubStatusArmed | str,
        buckboost: AlarmHubStatusBuckboost | str,
        current_meter_channel_status: dict[str, AlarmHubStatusCurrentMeterChannelStatusValue],
        current_meter_status: dict[str, AlarmHubStatusCurrentMeterStatusValue],
        input: dict[str, AlarmHubStatusInputValue],
        output: dict[str, AlarmHubStatusOutputValue],
        power_meter: dict[str, AlarmHubStatusPowerMeterValue],
        auxiliary_power_terminal_status: dict[str, AlarmHubStatusAuxiliaryPowerTerminalStatusValue] | Unset = UNSET,
        battery: AlarmHubStatusBattery | Unset = UNSET,
        connector: AlarmHubStatusConnector | Unset = UNSET,
        cover: AlarmHubStatusCover | Unset = UNSET,
        device_tamper_status: AlarmHubStatusDeviceTamperStatus | str | Unset = UNSET,
        emergency_terminal_status: AlarmHubStatusEmergencyTerminalStatus | None | Unset = UNSET,
        input_power: AlarmHubStatusInputPower | Unset = UNSET,
        input_terminal_status: dict[str, AlarmHubStatusInputTerminalStatusValue] | Unset = UNSET,
        output_terminal_status: dict[str, AlarmHubStatusOutputTerminalStatusValue] | Unset = UNSET,
        poeout: AlarmHubStatusPoeout | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "armed": armed,
                "auxiliaryPowerTerminalStatus": auxiliary_power_terminal_status,
                "battery": battery,
                "buckboost": buckboost,
                "connector": connector,
                "cover": cover,
                "currentMeterChannelStatus": current_meter_channel_status,
                "currentMeterStatus": current_meter_status,
                "deviceTamperStatus": device_tamper_status,
                "emergencyTerminalStatus": emergency_terminal_status,
                "input": input,
                "inputPower": input_power,
                "inputTerminalStatus": input_terminal_status,
                "output": output,
                "outputTerminalStatus": output_terminal_status,
                "poeout": poeout,
                "powerMeter": power_meter,
            }
        )

    @property
    def armed(self) -> AlarmHubStatusArmed | str:
        return self._required("armed", open_enum(AlarmHubStatusArmed))

    @property
    def auxiliary_power_terminal_status(self) -> dict[str, AlarmHubStatusAuxiliaryPowerTerminalStatusValue] | None:
        return self._optional(
            "auxiliaryPowerTerminalStatus", map_of(AlarmHubStatusAuxiliaryPowerTerminalStatusValue.from_raw)
        )

    @property
    def battery(self) -> AlarmHubStatusBattery | None:
        return self._optional("battery", AlarmHubStatusBattery.from_raw)

    @property
    def buckboost(self) -> AlarmHubStatusBuckboost | str:
        return self._required("buckboost", open_enum(AlarmHubStatusBuckboost))

    @property
    def connector(self) -> AlarmHubStatusConnector | None:
        return self._optional("connector", AlarmHubStatusConnector.from_raw)

    @property
    def cover(self) -> AlarmHubStatusCover | None:
        return self._optional("cover", AlarmHubStatusCover.from_raw)

    @property
    def current_meter_channel_status(self) -> dict[str, AlarmHubStatusCurrentMeterChannelStatusValue]:
        return self._required(
            "currentMeterChannelStatus", map_of(AlarmHubStatusCurrentMeterChannelStatusValue.from_raw)
        )

    @property
    def current_meter_status(self) -> dict[str, AlarmHubStatusCurrentMeterStatusValue]:
        return self._required("currentMeterStatus", map_of(AlarmHubStatusCurrentMeterStatusValue.from_raw))

    @property
    def device_tamper_status(self) -> AlarmHubStatusDeviceTamperStatus | str | None:
        return self._optional("deviceTamperStatus", open_enum(AlarmHubStatusDeviceTamperStatus))

    @property
    def emergency_terminal_status(self) -> AlarmHubStatusEmergencyTerminalStatus | None:
        return self._optional("emergencyTerminalStatus", AlarmHubStatusEmergencyTerminalStatus.from_raw)

    @property
    def input(self) -> dict[str, AlarmHubStatusInputValue]:
        return self._required("input", map_of(AlarmHubStatusInputValue.from_raw))

    @property
    def input_power(self) -> AlarmHubStatusInputPower | None:
        return self._optional("inputPower", AlarmHubStatusInputPower.from_raw)

    @property
    def input_terminal_status(self) -> dict[str, AlarmHubStatusInputTerminalStatusValue] | None:
        return self._optional("inputTerminalStatus", map_of(AlarmHubStatusInputTerminalStatusValue.from_raw))

    @property
    def output(self) -> dict[str, AlarmHubStatusOutputValue]:
        return self._required("output", map_of(AlarmHubStatusOutputValue.from_raw))

    @property
    def output_terminal_status(self) -> dict[str, AlarmHubStatusOutputTerminalStatusValue] | None:
        return self._optional("outputTerminalStatus", map_of(AlarmHubStatusOutputTerminalStatusValue.from_raw))

    @property
    def poeout(self) -> AlarmHubStatusPoeout | None:
        return self._optional("poeout", AlarmHubStatusPoeout.from_raw)

    @property
    def power_meter(self) -> dict[str, AlarmHubStatusPowerMeterValue]:
        return self._required("powerMeter", map_of(AlarmHubStatusPowerMeterValue.from_raw))


class AlarmHubStatusArmed(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ON = "on"
    OFF = "off"


class AlarmHubStatusAuxiliaryPowerTerminalStatusValue(Model):
    """AlarmHubStatusAuxiliaryPowerTerminalStatusValue object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        minus_pin_status: AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus | str,
        plus_pin_status: AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus | str,
        status: AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatus | str,
        current_ma: float | Unset = UNSET,
        load_percent: float | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "currentMa": current_ma,
                "loadPercent": load_percent,
                "minusPinStatus": minus_pin_status,
                "plusPinStatus": plus_pin_status,
                "status": status,
            }
        )

    @property
    def current_ma(self) -> float | None:
        return self._optional("currentMa")

    @property
    def load_percent(self) -> float | None:
        return self._optional("loadPercent")

    @property
    def minus_pin_status(self) -> AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus | str:
        return self._required(
            "minusPinStatus", open_enum(AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus)
        )

    @property
    def plus_pin_status(self) -> AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus | str:
        return self._required("plusPinStatus", open_enum(AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus))

    @property
    def status(self) -> AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatus | str:
        return self._required("status", open_enum(AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatus))


class AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DISABLED = "disabled"
    IDLE = "idle"
    NOT_CONNECTED = "not-connected"
    TAMPER = "tamper"
    TRIGGERED = "triggered"
    CUT = "cut"
    SHORT = "short"


class AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DISABLED = "disabled"
    IDLE = "idle"
    NOT_CONNECTED = "not-connected"
    TAMPER = "tamper"
    TRIGGERED = "triggered"
    CUT = "cut"
    SHORT = "short"


class AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NOT_CONNECTED = "not-connected"
    PARTIALLY_CONNECTED = "partially-connected"
    CONNECTED = "connected"


class AlarmHubStatusBattery(Model):
    """AlarmHubStatusBattery object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        battery_status: AlarmHubStatusBatteryBatteryStatus | str | Unset = UNSET,
        charging: AlarmHubStatusBatteryCharging | str | Unset = UNSET,
        connection: AlarmHubStatusBatteryConnection | str | Unset = UNSET,
        voltage: float | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "batteryStatus": battery_status,
                "charging": charging,
                "connection": connection,
                "voltage": voltage,
            }
        )

    @property
    def battery_status(self) -> AlarmHubStatusBatteryBatteryStatus | str | None:
        return self._optional("batteryStatus", open_enum(AlarmHubStatusBatteryBatteryStatus))

    @property
    def charging(self) -> AlarmHubStatusBatteryCharging | str | None:
        return self._optional("charging", open_enum(AlarmHubStatusBatteryCharging))

    @property
    def connection(self) -> AlarmHubStatusBatteryConnection | str | None:
        return self._optional("connection", open_enum(AlarmHubStatusBatteryConnection))

    @property
    def voltage(self) -> float | None:
        return self._optional("voltage")


class AlarmHubStatusBatteryBatteryStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    OK = "ok"
    LOW = "low"
    CRITICAL = "critical"


class AlarmHubStatusBatteryCharging(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ON = "on"
    OFF = "off"


class AlarmHubStatusBatteryConnection(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


class AlarmHubStatusBuckboost(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ON = "on"
    OFF = "off"


class AlarmHubStatusConnector(Model):
    """AlarmHubStatusConnector object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        n12v: dict[str, AlarmHubStatusConnectorN12VValue] | Unset = UNSET,
        battery: AlarmHubStatusConnectorBattery | str | Unset = UNSET,
        emergency: AlarmHubStatusConnectorEmergency | Unset = UNSET,
        poeout: AlarmHubStatusConnectorPoeout | str | Unset = UNSET,
        relay: dict[str, AlarmHubStatusConnectorRelayValue] | Unset = UNSET,
        tb: dict[str, AlarmHubStatusConnectorTbValue] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "12v": n12v,
                "battery": battery,
                "emergency": emergency,
                "poeout": poeout,
                "relay": relay,
                "tb": tb,
            }
        )

    @property
    def n12v(self) -> dict[str, AlarmHubStatusConnectorN12VValue] | None:
        return self._optional("12v", map_of(AlarmHubStatusConnectorN12VValue.from_raw))

    @property
    def battery(self) -> AlarmHubStatusConnectorBattery | str | None:
        return self._optional("battery", open_enum(AlarmHubStatusConnectorBattery))

    @property
    def emergency(self) -> AlarmHubStatusConnectorEmergency | None:
        return self._optional("emergency", AlarmHubStatusConnectorEmergency.from_raw)

    @property
    def poeout(self) -> AlarmHubStatusConnectorPoeout | str | None:
        return self._optional("poeout", open_enum(AlarmHubStatusConnectorPoeout))

    @property
    def relay(self) -> dict[str, AlarmHubStatusConnectorRelayValue] | None:
        return self._optional("relay", map_of(AlarmHubStatusConnectorRelayValue.from_raw))

    @property
    def tb(self) -> dict[str, AlarmHubStatusConnectorTbValue] | None:
        return self._optional("tb", map_of(AlarmHubStatusConnectorTbValue.from_raw))


class AlarmHubStatusConnectorBattery(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


class AlarmHubStatusConnectorEmergency(Model):
    """AlarmHubStatusConnectorEmergency object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        plus: AlarmHubStatusConnectorEmergencyPlus | str,
        minus: AlarmHubStatusConnectorEmergencyMinus | str,
    ) -> None:
        super().__init__(
            {
                "+": plus,
                "-": minus,
            }
        )

    @property
    def plus(self) -> AlarmHubStatusConnectorEmergencyPlus | str:
        return self._required("+", open_enum(AlarmHubStatusConnectorEmergencyPlus))

    @property
    def minus(self) -> AlarmHubStatusConnectorEmergencyMinus | str:
        return self._required("-", open_enum(AlarmHubStatusConnectorEmergencyMinus))


class AlarmHubStatusConnectorEmergencyMinus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


class AlarmHubStatusConnectorEmergencyPlus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


class AlarmHubStatusConnectorN12VValue(Model):
    """AlarmHubStatusConnectorN12VValue object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        plus: AlarmHubStatusConnectorN12VValuePlus | str,
        minus: AlarmHubStatusConnectorN12VValueMinus | str,
    ) -> None:
        super().__init__(
            {
                "+": plus,
                "-": minus,
            }
        )

    @property
    def plus(self) -> AlarmHubStatusConnectorN12VValuePlus | str:
        return self._required("+", open_enum(AlarmHubStatusConnectorN12VValuePlus))

    @property
    def minus(self) -> AlarmHubStatusConnectorN12VValueMinus | str:
        return self._required("-", open_enum(AlarmHubStatusConnectorN12VValueMinus))


class AlarmHubStatusConnectorN12VValueMinus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


class AlarmHubStatusConnectorN12VValuePlus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


class AlarmHubStatusConnectorPoeout(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


class AlarmHubStatusConnectorRelayValue(Model):
    """AlarmHubStatusConnectorRelayValue object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        com: AlarmHubStatusConnectorRelayValueCom | str,
        nc: AlarmHubStatusConnectorRelayValueNc | str,
        no: AlarmHubStatusConnectorRelayValueNo | str,
    ) -> None:
        super().__init__(
            {
                "com": com,
                "nc": nc,
                "no": no,
            }
        )

    @property
    def com(self) -> AlarmHubStatusConnectorRelayValueCom | str:
        return self._required("com", open_enum(AlarmHubStatusConnectorRelayValueCom))

    @property
    def nc(self) -> AlarmHubStatusConnectorRelayValueNc | str:
        return self._required("nc", open_enum(AlarmHubStatusConnectorRelayValueNc))

    @property
    def no(self) -> AlarmHubStatusConnectorRelayValueNo | str:
        return self._required("no", open_enum(AlarmHubStatusConnectorRelayValueNo))


class AlarmHubStatusConnectorRelayValueCom(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


class AlarmHubStatusConnectorRelayValueNc(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


class AlarmHubStatusConnectorRelayValueNo(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


class AlarmHubStatusConnectorTbValue(Model):
    """AlarmHubStatusConnectorTbValue object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        plus: AlarmHubStatusConnectorTbValuePlus | str,
        minus: AlarmHubStatusConnectorTbValueMinus | str,
    ) -> None:
        super().__init__(
            {
                "+": plus,
                "-": minus,
            }
        )

    @property
    def plus(self) -> AlarmHubStatusConnectorTbValuePlus | str:
        return self._required("+", open_enum(AlarmHubStatusConnectorTbValuePlus))

    @property
    def minus(self) -> AlarmHubStatusConnectorTbValueMinus | str:
        return self._required("-", open_enum(AlarmHubStatusConnectorTbValueMinus))


class AlarmHubStatusConnectorTbValueMinus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


class AlarmHubStatusConnectorTbValuePlus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


class AlarmHubStatusCover(Model):
    """AlarmHubStatusCover object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        distance: int | Unset = UNSET,
        status: AlarmHubStatusCoverStatus | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "distance": distance,
                "status": status,
            }
        )

    @property
    def distance(self) -> int | None:
        return self._optional("distance")

    @property
    def status(self) -> AlarmHubStatusCoverStatus | str | None:
        return self._optional("status", open_enum(AlarmHubStatusCoverStatus))


class AlarmHubStatusCoverStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    OPEN = "open"
    CLOSE = "close"


class AlarmHubStatusCurrentMeterChannelStatusValue(Model):
    """AlarmHubStatusCurrentMeterChannelStatusValue object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        critical_alarm: AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarm | str,
        critical_threshold: float,
        value: float,
        warning_alarm: AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarm | str,
        warning_threshold: float,
    ) -> None:
        super().__init__(
            {
                "criticalAlarm": critical_alarm,
                "criticalThreshold": critical_threshold,
                "value": value,
                "warningAlarm": warning_alarm,
                "warningThreshold": warning_threshold,
            }
        )

    @property
    def critical_alarm(self) -> AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarm | str:
        return self._required("criticalAlarm", open_enum(AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarm))

    @property
    def critical_threshold(self) -> float:
        return self._required("criticalThreshold")

    @property
    def value(self) -> float:
        return self._required("value")

    @property
    def warning_alarm(self) -> AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarm | str:
        return self._required("warningAlarm", open_enum(AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarm))

    @property
    def warning_threshold(self) -> float:
        return self._required("warningThreshold")


class AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarm(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NORMAL = "normal"
    ALERT = "alert"


class AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarm(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NORMAL = "normal"
    ALERT = "alert"


class AlarmHubStatusCurrentMeterStatusValue(Model):
    """AlarmHubStatusCurrentMeterStatusValue object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        critical: AlarmHubStatusCurrentMeterStatusValueCritical | str,
        efuse: AlarmHubStatusCurrentMeterStatusValueEfuse | str,
        enable: AlarmHubStatusCurrentMeterStatusValueEnable | str,
        power_valid: AlarmHubStatusCurrentMeterStatusValuePowerValid | str,
        timing_control: AlarmHubStatusCurrentMeterStatusValueTimingControl | str,
        warning: AlarmHubStatusCurrentMeterStatusValueWarning | str,
    ) -> None:
        super().__init__(
            {
                "critical": critical,
                "efuse": efuse,
                "enable": enable,
                "powerValid": power_valid,
                "timingControl": timing_control,
                "warning": warning,
            }
        )

    @property
    def critical(self) -> AlarmHubStatusCurrentMeterStatusValueCritical | str:
        return self._required("critical", open_enum(AlarmHubStatusCurrentMeterStatusValueCritical))

    @property
    def efuse(self) -> AlarmHubStatusCurrentMeterStatusValueEfuse | str:
        return self._required("efuse", open_enum(AlarmHubStatusCurrentMeterStatusValueEfuse))

    @property
    def enable(self) -> AlarmHubStatusCurrentMeterStatusValueEnable | str:
        return self._required("enable", open_enum(AlarmHubStatusCurrentMeterStatusValueEnable))

    @property
    def power_valid(self) -> AlarmHubStatusCurrentMeterStatusValuePowerValid | str:
        return self._required("powerValid", open_enum(AlarmHubStatusCurrentMeterStatusValuePowerValid))

    @property
    def timing_control(self) -> AlarmHubStatusCurrentMeterStatusValueTimingControl | str:
        return self._required("timingControl", open_enum(AlarmHubStatusCurrentMeterStatusValueTimingControl))

    @property
    def warning(self) -> AlarmHubStatusCurrentMeterStatusValueWarning | str:
        return self._required("warning", open_enum(AlarmHubStatusCurrentMeterStatusValueWarning))


class AlarmHubStatusCurrentMeterStatusValueCritical(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NORMAL = "normal"
    ALERT = "alert"


class AlarmHubStatusCurrentMeterStatusValueEfuse(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NORMAL = "normal"
    WARNING = "warning"
    FAULT = "fault"


class AlarmHubStatusCurrentMeterStatusValueEnable(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ON = "on"
    OFF = "off"


class AlarmHubStatusCurrentMeterStatusValuePowerValid(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NORMAL = "normal"
    ALERT = "alert"


class AlarmHubStatusCurrentMeterStatusValueTimingControl(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NORMAL = "normal"
    ALERT = "alert"


class AlarmHubStatusCurrentMeterStatusValueWarning(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NORMAL = "normal"
    ALERT = "alert"


class AlarmHubStatusDeviceTamperStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    TAMPERED = "tampered"
    RESTORED = "restored"


class AlarmHubStatusEmergencyTerminalStatus(Model):
    """AlarmHubStatusEmergencyTerminalStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        minus_pin_status: AlarmHubStatusEmergencyTerminalStatusMinusPinStatus | str,
        plus_pin_status: AlarmHubStatusEmergencyTerminalStatusPlusPinStatus | str,
        terminal_status: AlarmHubStatusEmergencyTerminalStatusTerminalStatus | str,
        idle_sub_state: AlarmHubStatusEmergencyTerminalStatusIdleSubState | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "idleSubState": idle_sub_state,
                "minusPinStatus": minus_pin_status,
                "plusPinStatus": plus_pin_status,
                "terminalStatus": terminal_status,
            }
        )

    @property
    def idle_sub_state(self) -> AlarmHubStatusEmergencyTerminalStatusIdleSubState | str | None:
        return self._optional("idleSubState", open_enum(AlarmHubStatusEmergencyTerminalStatusIdleSubState))

    @property
    def minus_pin_status(self) -> AlarmHubStatusEmergencyTerminalStatusMinusPinStatus | str:
        return self._required("minusPinStatus", open_enum(AlarmHubStatusEmergencyTerminalStatusMinusPinStatus))

    @property
    def plus_pin_status(self) -> AlarmHubStatusEmergencyTerminalStatusPlusPinStatus | str:
        return self._required("plusPinStatus", open_enum(AlarmHubStatusEmergencyTerminalStatusPlusPinStatus))

    @property
    def terminal_status(self) -> AlarmHubStatusEmergencyTerminalStatusTerminalStatus | str:
        return self._required("terminalStatus", open_enum(AlarmHubStatusEmergencyTerminalStatusTerminalStatus))


class AlarmHubStatusEmergencyTerminalStatusIdleSubState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    OPEN = "open"
    CLOSED = "closed"


class AlarmHubStatusEmergencyTerminalStatusMinusPinStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DISABLED = "disabled"
    IDLE = "idle"
    NOT_CONNECTED = "not-connected"
    TAMPER = "tamper"
    TRIGGERED = "triggered"
    CUT = "cut"
    SHORT = "short"


class AlarmHubStatusEmergencyTerminalStatusPlusPinStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DISABLED = "disabled"
    IDLE = "idle"
    NOT_CONNECTED = "not-connected"
    TAMPER = "tamper"
    TRIGGERED = "triggered"
    CUT = "cut"
    SHORT = "short"


class AlarmHubStatusEmergencyTerminalStatusTerminalStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DISABLED = "disabled"
    IDLE = "idle"
    NOT_CONNECTED = "not-connected"
    TAMPER = "tamper"
    TRIGGERED = "triggered"
    CUT = "cut"
    SHORT = "short"
    PARTIALLY_CONNECTED = "partially-connected"


class AlarmHubStatusInputPower(Model):
    """AlarmHubStatusInputPower object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        bt: AlarmHubStatusInputPowerBt | str | Unset = UNSET,
        typ1: AlarmHubStatusInputPowerTyp1 | str | Unset = UNSET,
        typ2: AlarmHubStatusInputPowerTyp2 | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "bt": bt,
                "typ1": typ1,
                "typ2": typ2,
            }
        )

    @property
    def bt(self) -> AlarmHubStatusInputPowerBt | str | None:
        return self._optional("bt", open_enum(AlarmHubStatusInputPowerBt))

    @property
    def typ1(self) -> AlarmHubStatusInputPowerTyp1 | str | None:
        return self._optional("typ1", open_enum(AlarmHubStatusInputPowerTyp1))

    @property
    def typ2(self) -> AlarmHubStatusInputPowerTyp2 | str | None:
        return self._optional("typ2", open_enum(AlarmHubStatusInputPowerTyp2))


class AlarmHubStatusInputPowerBt(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    LOW = "low"
    HIGH = "high"


class AlarmHubStatusInputPowerTyp1(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    LOW = "low"
    HIGH = "high"


class AlarmHubStatusInputPowerTyp2(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    LOW = "low"
    HIGH = "high"


class AlarmHubStatusInputTerminalStatusValue(Model):
    """AlarmHubStatusInputTerminalStatusValue object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        minus_pin_status: AlarmHubStatusInputTerminalStatusValueMinusPinStatus | str,
        plus_pin_status: AlarmHubStatusInputTerminalStatusValuePlusPinStatus | str,
        terminal_status: AlarmHubStatusInputTerminalStatusValueTerminalStatus | str,
        idle_sub_state: AlarmHubStatusInputTerminalStatusValueIdleSubState | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "idleSubState": idle_sub_state,
                "minusPinStatus": minus_pin_status,
                "plusPinStatus": plus_pin_status,
                "terminalStatus": terminal_status,
            }
        )

    @property
    def idle_sub_state(self) -> AlarmHubStatusInputTerminalStatusValueIdleSubState | str | None:
        return self._optional("idleSubState", open_enum(AlarmHubStatusInputTerminalStatusValueIdleSubState))

    @property
    def minus_pin_status(self) -> AlarmHubStatusInputTerminalStatusValueMinusPinStatus | str:
        return self._required("minusPinStatus", open_enum(AlarmHubStatusInputTerminalStatusValueMinusPinStatus))

    @property
    def plus_pin_status(self) -> AlarmHubStatusInputTerminalStatusValuePlusPinStatus | str:
        return self._required("plusPinStatus", open_enum(AlarmHubStatusInputTerminalStatusValuePlusPinStatus))

    @property
    def terminal_status(self) -> AlarmHubStatusInputTerminalStatusValueTerminalStatus | str:
        return self._required("terminalStatus", open_enum(AlarmHubStatusInputTerminalStatusValueTerminalStatus))


class AlarmHubStatusInputTerminalStatusValueIdleSubState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    OPEN = "open"
    CLOSED = "closed"


class AlarmHubStatusInputTerminalStatusValueMinusPinStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DISABLED = "disabled"
    IDLE = "idle"
    NOT_CONNECTED = "not-connected"
    TAMPER = "tamper"
    TRIGGERED = "triggered"
    CUT = "cut"
    SHORT = "short"


class AlarmHubStatusInputTerminalStatusValuePlusPinStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DISABLED = "disabled"
    IDLE = "idle"
    NOT_CONNECTED = "not-connected"
    TAMPER = "tamper"
    TRIGGERED = "triggered"
    CUT = "cut"
    SHORT = "short"


class AlarmHubStatusInputTerminalStatusValueTerminalStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DISABLED = "disabled"
    IDLE = "idle"
    NOT_CONNECTED = "not-connected"
    TAMPER = "tamper"
    TRIGGERED = "triggered"
    CUT = "cut"
    SHORT = "short"
    PARTIALLY_CONNECTED = "partially-connected"


class AlarmHubStatusInputValue(Model):
    """AlarmHubStatusInputValue object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        enable: AlarmHubStatusInputValueEnable | str,
        eolr: int,
        resistor: float,
        status: AlarmHubStatusInputValueStatus | str,
        trigger: int,
        type: str,
        allowed_arming_profiles: list[str] | Unset = UNSET,
        camera_id: str | None | Unset = UNSET,
        input_type: AlarmHubStatusInputValueInputType | str | Unset = UNSET,
        last_triggered_at: float | None | Unset = UNSET,
        name: str | Unset = UNSET,
        power_reset: bool | Unset = UNSET,
        trigger_on_current_arming_profile: AlarmHubStatusInputValueTriggerOnCurrentArmingProfile | str | Unset = UNSET,
        trigger_when_disarmed: AlarmHubStatusInputValueTriggerWhenDisarmed | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "allowedArmingProfiles": allowed_arming_profiles,
                "cameraId": camera_id,
                "enable": enable,
                "eolr": eolr,
                "inputType": input_type,
                "lastTriggeredAt": last_triggered_at,
                "name": name,
                "powerReset": power_reset,
                "resistor": resistor,
                "status": status,
                "trigger": trigger,
                "triggerOnCurrentArmingProfile": trigger_on_current_arming_profile,
                "triggerWhenDisarmed": trigger_when_disarmed,
                "type": type,
            }
        )

    @property
    def allowed_arming_profiles(self) -> list[str] | None:
        return self._optional("allowedArmingProfiles")

    @property
    def camera_id(self) -> str | None:
        return self._optional("cameraId")

    @property
    def enable(self) -> AlarmHubStatusInputValueEnable | str:
        return self._required("enable", open_enum(AlarmHubStatusInputValueEnable))

    @property
    def eolr(self) -> int:
        return self._required("eolr")

    @property
    def input_type(self) -> AlarmHubStatusInputValueInputType | str | None:
        return self._optional("inputType", open_enum(AlarmHubStatusInputValueInputType))

    @property
    def last_triggered_at(self) -> float | None:
        return self._optional("lastTriggeredAt")

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def power_reset(self) -> bool | None:
        return self._optional("powerReset")

    @property
    def resistor(self) -> float:
        return self._required("resistor")

    @property
    def status(self) -> AlarmHubStatusInputValueStatus | str:
        return self._required("status", open_enum(AlarmHubStatusInputValueStatus))

    @property
    def trigger(self) -> int:
        return self._required("trigger")

    @property
    def trigger_on_current_arming_profile(self) -> AlarmHubStatusInputValueTriggerOnCurrentArmingProfile | str | None:
        return self._optional(
            "triggerOnCurrentArmingProfile", open_enum(AlarmHubStatusInputValueTriggerOnCurrentArmingProfile)
        )

    @property
    def trigger_when_disarmed(self) -> AlarmHubStatusInputValueTriggerWhenDisarmed | str | None:
        return self._optional("triggerWhenDisarmed", open_enum(AlarmHubStatusInputValueTriggerWhenDisarmed))

    @property
    def type(self) -> str:
        return self._required("type")


class AlarmHubStatusInputValueEnable(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ON = "on"
    OFF = "off"


class AlarmHubStatusInputValueInputType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    MOTION = "MOTION"
    ENTRY = "ENTRY"
    SMOKE = "SMOKE"
    GLASS_BREAK = "GLASS_BREAK"
    EMERGENCY_BUTTON = "EMERGENCY_BUTTON"


class AlarmHubStatusInputValueStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NORMAL = "normal"
    ALARM = "alarm"
    FAULT = "fault"
    SHORT = "short"
    CUT = "cut"


class AlarmHubStatusInputValueTriggerOnCurrentArmingProfile(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ON = "on"
    OFF = "off"


class AlarmHubStatusInputValueTriggerWhenDisarmed(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ON = "on"
    OFF = "off"


class AlarmHubStatusOutputTerminalStatusValue(Model):
    """AlarmHubStatusOutputTerminalStatusValue object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        efuse_alert: AlarmHubStatusOutputTerminalStatusValueEfuseAlert | str,
        mode: AlarmHubStatusOutputTerminalStatusValueMode | str,
        pins: AlarmHubStatusOutputTerminalStatusValuePins,
        status_label: AlarmHubStatusOutputTerminalStatusValueStatusLabel | str,
        wired_pins: list[AlarmHubStatusOutputTerminalStatusValueWiredPin | str],
    ) -> None:
        super().__init__(
            {
                "efuseAlert": efuse_alert,
                "mode": mode,
                "pins": pins,
                "statusLabel": status_label,
                "wiredPins": wired_pins,
            }
        )

    @property
    def efuse_alert(self) -> AlarmHubStatusOutputTerminalStatusValueEfuseAlert | str:
        return self._required("efuseAlert", open_enum(AlarmHubStatusOutputTerminalStatusValueEfuseAlert))

    @property
    def mode(self) -> AlarmHubStatusOutputTerminalStatusValueMode | str:
        return self._required("mode", open_enum(AlarmHubStatusOutputTerminalStatusValueMode))

    @property
    def pins(self) -> AlarmHubStatusOutputTerminalStatusValuePins:
        return self._required("pins", AlarmHubStatusOutputTerminalStatusValuePins.from_raw)

    @property
    def status_label(self) -> AlarmHubStatusOutputTerminalStatusValueStatusLabel | str:
        return self._required("statusLabel", open_enum(AlarmHubStatusOutputTerminalStatusValueStatusLabel))

    @property
    def wired_pins(self) -> list[AlarmHubStatusOutputTerminalStatusValueWiredPin | str]:
        return self._required("wiredPins", list_of(open_enum(AlarmHubStatusOutputTerminalStatusValueWiredPin)))


class AlarmHubStatusOutputTerminalStatusValueEfuseAlert(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NONE = "none"
    HIGH_CURRENT = "high-current"
    OVER_CURRENT = "over-current"


class AlarmHubStatusOutputTerminalStatusValueMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DRY_CONTACT = "dry-contact"
    POWERED_12V = "powered-12v"


class AlarmHubStatusOutputTerminalStatusValuePins(Model):
    """AlarmHubStatusOutputTerminalStatusValuePins object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        com: AlarmHubStatusOutputTerminalStatusValuePinsCom | str,
        nc: AlarmHubStatusOutputTerminalStatusValuePinsNc | str,
        no: AlarmHubStatusOutputTerminalStatusValuePinsNo | str,
    ) -> None:
        super().__init__(
            {
                "com": com,
                "nc": nc,
                "no": no,
            }
        )

    @property
    def com(self) -> AlarmHubStatusOutputTerminalStatusValuePinsCom | str:
        return self._required("com", open_enum(AlarmHubStatusOutputTerminalStatusValuePinsCom))

    @property
    def nc(self) -> AlarmHubStatusOutputTerminalStatusValuePinsNc | str:
        return self._required("nc", open_enum(AlarmHubStatusOutputTerminalStatusValuePinsNc))

    @property
    def no(self) -> AlarmHubStatusOutputTerminalStatusValuePinsNo | str:
        return self._required("no", open_enum(AlarmHubStatusOutputTerminalStatusValuePinsNo))


class AlarmHubStatusOutputTerminalStatusValuePinsCom(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DISABLED = "disabled"
    IDLE = "idle"
    NOT_CONNECTED = "not-connected"
    TAMPER = "tamper"
    TRIGGERED = "triggered"
    CUT = "cut"
    SHORT = "short"


class AlarmHubStatusOutputTerminalStatusValuePinsNc(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DISABLED = "disabled"
    IDLE = "idle"
    NOT_CONNECTED = "not-connected"
    TAMPER = "tamper"
    TRIGGERED = "triggered"
    CUT = "cut"
    SHORT = "short"


class AlarmHubStatusOutputTerminalStatusValuePinsNo(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DISABLED = "disabled"
    IDLE = "idle"
    NOT_CONNECTED = "not-connected"
    TAMPER = "tamper"
    TRIGGERED = "triggered"
    CUT = "cut"
    SHORT = "short"


class AlarmHubStatusOutputTerminalStatusValueStatusLabel(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DISABLED = "disabled"
    OFF = "off"
    ACTIVE = "active"


class AlarmHubStatusOutputTerminalStatusValueWiredPin(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    PLUS = "+"
    MINUS = "-"
    NC = "nc"
    NO = "no"
    COM = "com"


class AlarmHubStatusOutputValue(Model):
    """AlarmHubStatusOutputValue object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        active: AlarmHubStatusOutputValueActive | str,
        enable: AlarmHubStatusOutputValueEnable | str,
        status: AlarmHubStatusOutputValueStatus | str,
        delay: int | Unset = UNSET,
        duration: int | Unset = UNSET,
        name: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "active": active,
                "delay": delay,
                "duration": duration,
                "enable": enable,
                "name": name,
                "status": status,
            }
        )

    @property
    def active(self) -> AlarmHubStatusOutputValueActive | str:
        return self._required("active", open_enum(AlarmHubStatusOutputValueActive))

    @property
    def delay(self) -> int | None:
        return self._optional("delay")

    @property
    def duration(self) -> int | None:
        return self._optional("duration")

    @property
    def enable(self) -> AlarmHubStatusOutputValueEnable | str:
        return self._required("enable", open_enum(AlarmHubStatusOutputValueEnable))

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def status(self) -> AlarmHubStatusOutputValueStatus | str:
        return self._required("status", open_enum(AlarmHubStatusOutputValueStatus))


class AlarmHubStatusOutputValueActive(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ON = "on"
    OFF = "off"


class AlarmHubStatusOutputValueEnable(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ON = "on"
    OFF = "off"


class AlarmHubStatusOutputValueStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    WET = "wet"
    DRY = "dry"


class AlarmHubStatusPoeout(Model):
    """AlarmHubStatusPoeout object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        connection: AlarmHubStatusPoeoutConnection | str | Unset = UNSET,
        power_supply: AlarmHubStatusPoeoutPowerSupply | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "connection": connection,
                "powerSupply": power_supply,
            }
        )

    @property
    def connection(self) -> AlarmHubStatusPoeoutConnection | str | None:
        return self._optional("connection", open_enum(AlarmHubStatusPoeoutConnection))

    @property
    def power_supply(self) -> AlarmHubStatusPoeoutPowerSupply | str | None:
        return self._optional("powerSupply", open_enum(AlarmHubStatusPoeoutPowerSupply))


class AlarmHubStatusPoeoutConnection(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


class AlarmHubStatusPoeoutPowerSupply(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ON = "on"
    OFF = "off"


class AlarmHubStatusPowerMeterValue(Model):
    """AlarmHubStatusPowerMeterValue object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        alarm: AlarmHubStatusPowerMeterValueAlarm | str,
        current: float,
        efuse: AlarmHubStatusPowerMeterValueEfuse | str,
        enable: AlarmHubStatusPowerMeterValueEnable | str,
        power: float,
        power_threshold: float,
        voltage: float,
    ) -> None:
        super().__init__(
            {
                "alarm": alarm,
                "current": current,
                "efuse": efuse,
                "enable": enable,
                "power": power,
                "powerThreshold": power_threshold,
                "voltage": voltage,
            }
        )

    @property
    def alarm(self) -> AlarmHubStatusPowerMeterValueAlarm | str:
        return self._required("alarm", open_enum(AlarmHubStatusPowerMeterValueAlarm))

    @property
    def current(self) -> float:
        return self._required("current")

    @property
    def efuse(self) -> AlarmHubStatusPowerMeterValueEfuse | str:
        return self._required("efuse", open_enum(AlarmHubStatusPowerMeterValueEfuse))

    @property
    def enable(self) -> AlarmHubStatusPowerMeterValueEnable | str:
        return self._required("enable", open_enum(AlarmHubStatusPowerMeterValueEnable))

    @property
    def power(self) -> float:
        return self._required("power")

    @property
    def power_threshold(self) -> float:
        return self._required("powerThreshold")

    @property
    def voltage(self) -> float:
        return self._required("voltage")


class AlarmHubStatusPowerMeterValueAlarm(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NORMAL = "normal"
    ALERT = "alert"


class AlarmHubStatusPowerMeterValueEfuse(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NORMAL = "normal"
    WARNING = "warning"
    FAULT = "fault"


class AlarmHubStatusPowerMeterValueEnable(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ON = "on"
    OFF = "off"


class AlarmHubTamperEvent(Model):
    """AlarmHubTamperEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        metadata: AlarmHubTamperEventMetadata | Unset = UNSET,
        model_key: str = "event",
        type: str = "alarmHubTamper",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> AlarmHubTamperEventMetadata | None:
        return self._optional("metadata", AlarmHubTamperEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class AlarmHubTamperEventMetadata(Model):
    """AlarmHubTamperEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        alarm_type: AlarmHubTamperEventMetadataAlarmType,
        device_id: AlarmHubTamperEventMetadataDeviceId,
        device_name: AlarmHubTamperEventMetadataDeviceName,
        pin: AlarmHubTamperEventMetadataPin,
        status: AlarmHubTamperEventMetadataStatus,
    ) -> None:
        super().__init__(
            {
                "alarmType": alarm_type,
                "deviceId": device_id,
                "deviceName": device_name,
                "pin": pin,
                "status": status,
            }
        )

    @property
    def alarm_type(self) -> AlarmHubTamperEventMetadataAlarmType:
        return self._required("alarmType", AlarmHubTamperEventMetadataAlarmType.from_raw)

    @property
    def device_id(self) -> AlarmHubTamperEventMetadataDeviceId:
        return self._required("deviceId", AlarmHubTamperEventMetadataDeviceId.from_raw)

    @property
    def device_name(self) -> AlarmHubTamperEventMetadataDeviceName:
        return self._required("deviceName", AlarmHubTamperEventMetadataDeviceName.from_raw)

    @property
    def pin(self) -> AlarmHubTamperEventMetadataPin:
        return self._required("pin", AlarmHubTamperEventMetadataPin.from_raw)

    @property
    def status(self) -> AlarmHubTamperEventMetadataStatus:
        return self._required("status", AlarmHubTamperEventMetadataStatus.from_raw)


class AlarmHubTamperEventMetadataAlarmType(Model):
    """AlarmHubTamperEventMetadataAlarmType object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: AlarmHubTamperEventMetadataAlarmTypeText | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> AlarmHubTamperEventMetadataAlarmTypeText | str:
        return self._required("text", open_enum(AlarmHubTamperEventMetadataAlarmTypeText))


class AlarmHubTamperEventMetadataAlarmTypeText(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SMOKE = "smoke"
    CO = "CO"
    GLASS_BREAK = "glassBreak"
    SENSOR_BUTTON_PRESS = "sensorButtonPress"
    TAMPER = "tamper"
    SHORT = "short"
    CUT = "cut"


class AlarmHubTamperEventMetadataDeviceId(Model):
    """AlarmHubTamperEventMetadataDeviceId object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubTamperEventMetadataDeviceName(Model):
    """AlarmHubTamperEventMetadataDeviceName object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubTamperEventMetadataPin(Model):
    """AlarmHubTamperEventMetadataPin object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubTamperEventMetadataStatus(Model):
    """AlarmHubTamperEventMetadataStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class AlarmHubsPatchRequest(Model):
    """AlarmHubsPatchRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "name": name,
            }
        )

    @property
    def name(self) -> str | None:
        return self._optional("name")


class AlarmHubsTriggerOutputRequest(Model):
    """AlarmHubsTriggerOutputRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        delay: int | Unset = UNSET,
        duration: int | Unset = UNSET,
        enable: bool | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "delay": delay,
                "duration": duration,
                "enable": enable,
            }
        )

    @property
    def delay(self) -> int | None:
        return self._optional("delay")

    @property
    def duration(self) -> int | None:
        return self._optional("duration")

    @property
    def enable(self) -> bool | None:
        return self._optional("enable")


class AlarmSettings(Model):
    """AlarmSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_enabled: bool | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "isEnabled": is_enabled,
            }
        )

    @property
    def is_enabled(self) -> bool | None:
        return self._optional("isEnabled")


class ArmProfile(Model):
    """ArmProfile object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        activation_delay: float,
        automations: list[str],
        created_at: float,
        creator: str | None,
        id: str,
        name: str,
        record_everything: bool,
        schedules: list[ArmSchedule],
        updated_at: float,
    ) -> None:
        super().__init__(
            {
                "activationDelay": activation_delay,
                "automations": automations,
                "createdAt": created_at,
                "creator": creator,
                "id": id,
                "name": name,
                "recordEverything": record_everything,
                "schedules": schedules,
                "updatedAt": updated_at,
            }
        )

    @property
    def activation_delay(self) -> float:
        return self._required("activationDelay")

    @property
    def automations(self) -> list[str]:
        return self._required("automations")

    @property
    def created_at(self) -> float:
        return self._required("createdAt")

    @property
    def creator(self) -> str | None:
        return self._required("creator")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def record_everything(self) -> bool:
        return self._required("recordEverything")

    @property
    def schedules(self) -> list[ArmSchedule]:
        return self._required("schedules", list_of(ArmSchedule.from_raw))

    @property
    def updated_at(self) -> float:
        return self._required("updatedAt")


class ArmProfilesCreateRequest(Model):
    """ArmProfilesCreateRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        activation_delay: float,
        automations: list[str],
        name: str,
        record_everything: bool,
        schedules: list[ArmSchedule],
    ) -> None:
        super().__init__(
            {
                "activationDelay": activation_delay,
                "automations": automations,
                "name": name,
                "recordEverything": record_everything,
                "schedules": schedules,
            }
        )

    @property
    def activation_delay(self) -> float:
        return self._required("activationDelay")

    @property
    def automations(self) -> list[str]:
        return self._required("automations")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def record_everything(self) -> bool:
        return self._required("recordEverything")

    @property
    def schedules(self) -> list[ArmSchedule]:
        return self._required("schedules", list_of(ArmSchedule.from_raw))


class ArmProfilesPatchRequest(Model):
    """ArmProfilesPatchRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        activation_delay: float | Unset = UNSET,
        automations: list[str] | Unset = UNSET,
        name: str | Unset = UNSET,
        record_everything: bool | Unset = UNSET,
        schedules: list[ArmSchedule] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "activationDelay": activation_delay,
                "automations": automations,
                "name": name,
                "recordEverything": record_everything,
                "schedules": schedules,
            }
        )

    @property
    def activation_delay(self) -> float | None:
        return self._optional("activationDelay")

    @property
    def automations(self) -> list[str] | None:
        return self._optional("automations")

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def record_everything(self) -> bool | None:
        return self._optional("recordEverything")

    @property
    def schedules(self) -> list[ArmSchedule] | None:
        return self._optional("schedules", list_of(ArmSchedule.from_raw))


class ArmProfilesPatchSettingsRequest(Model):
    """ArmProfilesPatchSettingsRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        arm_profile_id: str,
    ) -> None:
        super().__init__(
            {
                "armProfileId": arm_profile_id,
            }
        )

    @property
    def arm_profile_id(self) -> str:
        return self._required("armProfileId")


class ArmSchedule(Model):
    """ArmSchedule object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        end: str,
        start: str,
    ) -> None:
        super().__init__(
            {
                "end": end,
                "start": start,
            }
        )

    @property
    def end(self) -> str:
        return self._required("end")

    @property
    def start(self) -> str:
        return self._required("start")


class AssetFileType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ANIMATIONS = "animations"


class AudioType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ALRM_SMOKE = "alrmSmoke"
    ALRM_CMONX = "alrmCmonx"
    ALRM_SIREN = "alrmSiren"
    ALRM_BABY_CRY = "alrmBabyCry"
    ALRM_SPEAK = "alrmSpeak"
    ALRM_BARK = "alrmBark"
    ALRM_BURGLAR = "alrmBurglar"
    ALRM_CAR_HORN = "alrmCarHorn"
    ALRM_GLASS_BREAK = "alrmGlassBreak"


class BatteryStatus(Model):
    """BatteryStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_low: bool | Unset = UNSET,
        percentage: float | None | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "isLow": is_low,
                "percentage": percentage,
            }
        )

    @property
    def is_low(self) -> bool | None:
        return self._optional("isLow")

    @property
    def percentage(self) -> float | None:
        return self._optional("percentage")


class Bridge(Model):
    """Bridge object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        clients: list[str],
        guid: str | None,
        id: str,
        mac: str,
        max_clients: float,
        name: str | None,
        platform: str | None,
        state: DeviceState | str,
        type: str | None,
        model_key: str = "bridge",
    ) -> None:
        super().__init__(
            {
                "clients": clients,
                "guid": guid,
                "id": id,
                "mac": mac,
                "maxClients": max_clients,
                "modelKey": model_key,
                "name": name,
                "platform": platform,
                "state": state,
                "type": type,
            }
        )

    @property
    def clients(self) -> list[str]:
        return self._required("clients")

    @property
    def guid(self) -> str | None:
        return self._required("guid")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def mac(self) -> str:
        return self._required("mac")

    @property
    def max_clients(self) -> float:
        return self._required("maxClients")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def name(self) -> str | None:
        return self._required("name")

    @property
    def platform(self) -> str | None:
        return self._required("platform")

    @property
    def state(self) -> DeviceState | str:
        return self._required("state", open_enum(DeviceState))

    @property
    def type(self) -> str | None:
        return self._required("type")


class BridgesPatchRequest(Model):
    """BridgesPatchRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "name": name,
            }
        )

    @property
    def name(self) -> str | None:
        return self._optional("name")


class Camera(Model):
    """Camera object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        active_patrol_slot: float | None,
        feature_flags: CameraFeatureFlags,
        guid: str | None,
        has_package_camera: bool,
        hdr_type: HdrType | str,
        id: str,
        is_mic_enabled: bool,
        lcd_message: LcdMessageUnion,
        led_settings: LedSettings,
        mac: str,
        mic_volume: float,
        name: str | None,
        osd_settings: OsdSettings,
        smart_detect_settings: SmartDetectSettings,
        state: DeviceState | str,
        type: str | None,
        video_mode: VideoMode | str,
        model_key: str = "camera",
    ) -> None:
        super().__init__(
            {
                "activePatrolSlot": active_patrol_slot,
                "featureFlags": feature_flags,
                "guid": guid,
                "hasPackageCamera": has_package_camera,
                "hdrType": hdr_type,
                "id": id,
                "isMicEnabled": is_mic_enabled,
                "lcdMessage": lcd_message,
                "ledSettings": led_settings,
                "mac": mac,
                "micVolume": mic_volume,
                "modelKey": model_key,
                "name": name,
                "osdSettings": osd_settings,
                "smartDetectSettings": smart_detect_settings,
                "state": state,
                "type": type,
                "videoMode": video_mode,
            }
        )

    @property
    def active_patrol_slot(self) -> float | None:
        return self._required("activePatrolSlot")

    @property
    def feature_flags(self) -> CameraFeatureFlags:
        return self._required("featureFlags", CameraFeatureFlags.from_raw)

    @property
    def guid(self) -> str | None:
        return self._required("guid")

    @property
    def has_package_camera(self) -> bool:
        return self._required("hasPackageCamera")

    @property
    def hdr_type(self) -> HdrType | str:
        return self._required("hdrType", open_enum(HdrType))

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def is_mic_enabled(self) -> bool:
        return self._required("isMicEnabled")

    @property
    def lcd_message(self) -> LcdMessageUnion:
        return self._required("lcdMessage", LcdMessageUnion.from_raw)

    @property
    def led_settings(self) -> LedSettings:
        return self._required("ledSettings", LedSettings.from_raw)

    @property
    def mac(self) -> str:
        return self._required("mac")

    @property
    def mic_volume(self) -> float:
        return self._required("micVolume")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def name(self) -> str | None:
        return self._required("name")

    @property
    def osd_settings(self) -> OsdSettings:
        return self._required("osdSettings", OsdSettings.from_raw)

    @property
    def smart_detect_settings(self) -> SmartDetectSettings:
        return self._required("smartDetectSettings", SmartDetectSettings.from_raw)

    @property
    def state(self) -> DeviceState | str:
        return self._required("state", open_enum(DeviceState))

    @property
    def type(self) -> str | None:
        return self._required("type")

    @property
    def video_mode(self) -> VideoMode | str:
        return self._required("videoMode", open_enum(VideoMode))


class CameraDigitalInputChangedEvent(Model):
    """CameraDigitalInputChangedEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        metadata: CameraDigitalInputChangedEventMetadata,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "cameraDigitalInputChanged",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> CameraDigitalInputChangedEventMetadata:
        return self._required("metadata", CameraDigitalInputChangedEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class CameraDigitalInputChangedEventMetadata(Model):
    """CameraDigitalInputChangedEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        input_state: CameraDigitalInputChangedEventMetadataInputState,
        input_channel: CameraDigitalInputChangedEventMetadataInputChannel | Unset = UNSET,
        input_token: CameraDigitalInputChangedEventMetadataInputToken | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "inputChannel": input_channel,
                "inputState": input_state,
                "inputToken": input_token,
            }
        )

    @property
    def input_channel(self) -> CameraDigitalInputChangedEventMetadataInputChannel | None:
        return self._optional("inputChannel", CameraDigitalInputChangedEventMetadataInputChannel.from_raw)

    @property
    def input_state(self) -> CameraDigitalInputChangedEventMetadataInputState:
        return self._required("inputState", CameraDigitalInputChangedEventMetadataInputState.from_raw)

    @property
    def input_token(self) -> CameraDigitalInputChangedEventMetadataInputToken | None:
        return self._optional("inputToken", CameraDigitalInputChangedEventMetadataInputToken.from_raw)


class CameraDigitalInputChangedEventMetadataInputChannel(Model):
    """CameraDigitalInputChangedEventMetadataInputChannel object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class CameraDigitalInputChangedEventMetadataInputState(Model):
    """CameraDigitalInputChangedEventMetadataInputState object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: CameraDigitalInputChangedEventMetadataInputStateText | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> CameraDigitalInputChangedEventMetadataInputStateText | str:
        return self._required("text", open_enum(CameraDigitalInputChangedEventMetadataInputStateText))


class CameraDigitalInputChangedEventMetadataInputStateText(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CIRCUIT_CLOSED = "circuitClosed"
    CIRCUIT_OPEN = "circuitOpen"


class CameraDigitalInputChangedEventMetadataInputToken(Model):
    """CameraDigitalInputChangedEventMetadataInputToken object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class CameraFeatureFlags(Model):
    """CameraFeatureFlags object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        has_hdr: bool,
        has_led_status: bool,
        has_mic: bool,
        has_speaker: bool,
        smart_detect_audio_types: list[CameraFeatureFlagsSmartDetectAudioType | str],
        smart_detect_types: list[CameraFeatureFlagsSmartDetectType | str],
        support_full_hd_snapshot: bool,
        video_modes: list[CameraFeatureFlagsVideoMode | str],
    ) -> None:
        super().__init__(
            {
                "hasHdr": has_hdr,
                "hasLedStatus": has_led_status,
                "hasMic": has_mic,
                "hasSpeaker": has_speaker,
                "smartDetectAudioTypes": smart_detect_audio_types,
                "smartDetectTypes": smart_detect_types,
                "supportFullHdSnapshot": support_full_hd_snapshot,
                "videoModes": video_modes,
            }
        )

    @property
    def has_hdr(self) -> bool:
        return self._required("hasHdr")

    @property
    def has_led_status(self) -> bool:
        return self._required("hasLedStatus")

    @property
    def has_mic(self) -> bool:
        return self._required("hasMic")

    @property
    def has_speaker(self) -> bool:
        return self._required("hasSpeaker")

    @property
    def smart_detect_audio_types(self) -> list[CameraFeatureFlagsSmartDetectAudioType | str]:
        return self._required("smartDetectAudioTypes", list_of(open_enum(CameraFeatureFlagsSmartDetectAudioType)))

    @property
    def smart_detect_types(self) -> list[CameraFeatureFlagsSmartDetectType | str]:
        return self._required("smartDetectTypes", list_of(open_enum(CameraFeatureFlagsSmartDetectType)))

    @property
    def support_full_hd_snapshot(self) -> bool:
        return self._required("supportFullHdSnapshot")

    @property
    def video_modes(self) -> list[CameraFeatureFlagsVideoMode | str]:
        return self._required("videoModes", list_of(open_enum(CameraFeatureFlagsVideoMode)))


class CameraFeatureFlagsSmartDetectAudioType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ALRM_SMOKE = "alrmSmoke"
    ALRM_CMONX = "alrmCmonx"
    ALRM_SIREN = "alrmSiren"
    ALRM_BABY_CRY = "alrmBabyCry"
    ALRM_SPEAK = "alrmSpeak"
    ALRM_BARK = "alrmBark"
    ALRM_BURGLAR = "alrmBurglar"
    ALRM_CAR_HORN = "alrmCarHorn"
    ALRM_GLASS_BREAK = "alrmGlassBreak"


class CameraFeatureFlagsSmartDetectType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    PERSON = "person"
    VEHICLE = "vehicle"
    PACKAGE = "package"
    LICENSE_PLATE = "licensePlate"
    FACE = "face"
    ANIMAL = "animal"


class CameraFeatureFlagsVideoMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DEFAULT = "default"
    HIGH_FPS = "highFps"
    HOMEKIT = "homekit"
    SPORT = "sport"
    SLOW_SHUTTER = "slowShutter"
    LPR_REFLEX = "lprReflex"
    LPR_NONE_REFLEX = "lprNoneReflex"
    ANTI_FLICKER = "antiFlicker"


class CameraMotionEvent(Model):
    """CameraMotionEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "motion",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class CameraSmartDetectAudioEvent(Model):
    """CameraSmartDetectAudioEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        smart_detect_types: list[CameraSmartDetectAudioEventSmartDetectType | str] | None,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "smartAudioDetect",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "smartDetectTypes": smart_detect_types,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def smart_detect_types(self) -> list[CameraSmartDetectAudioEventSmartDetectType | str] | None:
        return self._required("smartDetectTypes", list_of(open_enum(CameraSmartDetectAudioEventSmartDetectType)))

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class CameraSmartDetectAudioEventSmartDetectType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ALRM_SMOKE = "alrmSmoke"
    ALRM_CMONX = "alrmCmonx"
    ALRM_SIREN = "alrmSiren"
    ALRM_BABY_CRY = "alrmBabyCry"
    ALRM_SPEAK = "alrmSpeak"
    ALRM_BARK = "alrmBark"
    ALRM_BURGLAR = "alrmBurglar"
    ALRM_CAR_HORN = "alrmCarHorn"
    ALRM_GLASS_BREAK = "alrmGlassBreak"


class CameraSmartDetectLineEvent(Model):
    """CameraSmartDetectLineEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        smart_detect_types: list[CameraSmartDetectLineEventSmartDetectType | str] | None,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "smartDetectLine",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "smartDetectTypes": smart_detect_types,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def smart_detect_types(self) -> list[CameraSmartDetectLineEventSmartDetectType | str] | None:
        return self._required("smartDetectTypes", list_of(open_enum(CameraSmartDetectLineEventSmartDetectType)))

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class CameraSmartDetectLineEventSmartDetectType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    PERSON = "person"
    VEHICLE = "vehicle"
    PACKAGE = "package"
    LICENSE_PLATE = "licensePlate"
    FACE = "face"
    ANIMAL = "animal"


class CameraSmartDetectLoiterEvent(Model):
    """CameraSmartDetectLoiterEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        smart_detect_types: list[CameraSmartDetectLoiterEventSmartDetectType | str] | None,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "smartDetectLoiterZone",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "smartDetectTypes": smart_detect_types,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def smart_detect_types(self) -> list[CameraSmartDetectLoiterEventSmartDetectType | str] | None:
        return self._required("smartDetectTypes", list_of(open_enum(CameraSmartDetectLoiterEventSmartDetectType)))

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class CameraSmartDetectLoiterEventSmartDetectType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    PERSON = "person"
    VEHICLE = "vehicle"
    PACKAGE = "package"
    LICENSE_PLATE = "licensePlate"
    FACE = "face"
    ANIMAL = "animal"


class CameraSmartDetectZoneEvent(Model):
    """CameraSmartDetectZoneEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        smart_detect_types: list[CameraSmartDetectZoneEventSmartDetectType | str] | None,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "smartDetectZone",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "smartDetectTypes": smart_detect_types,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def smart_detect_types(self) -> list[CameraSmartDetectZoneEventSmartDetectType | str] | None:
        return self._required("smartDetectTypes", list_of(open_enum(CameraSmartDetectZoneEventSmartDetectType)))

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class CameraSmartDetectZoneEventSmartDetectType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    PERSON = "person"
    VEHICLE = "vehicle"
    PACKAGE = "package"
    LICENSE_PLATE = "licensePlate"
    FACE = "face"
    ANIMAL = "animal"


class CamerasCreateRtspsStreamRequest(Model):
    """CamerasCreateRtspsStreamRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        qualities: list[ChannelQuality | str],
    ) -> None:
        super().__init__(
            {
                "qualities": qualities,
            }
        )

    @property
    def qualities(self) -> list[ChannelQuality | str]:
        return self._required("qualities", list_of(open_enum(ChannelQuality)))


class CamerasPatchRequest(Model):
    """CamerasPatchRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        hdr_type: HdrType | str | Unset = UNSET,
        lcd_message: LcdMessage | Unset = UNSET,
        led_settings: CamerasPatchRequestLedSettings | Unset = UNSET,
        mic_volume: float | Unset = UNSET,
        name: str | Unset = UNSET,
        osd_settings: CamerasPatchRequestOsdSettings | Unset = UNSET,
        smart_detect_settings: CamerasPatchRequestSmartDetectSettings | Unset = UNSET,
        video_mode: VideoMode | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "hdrType": hdr_type,
                "lcdMessage": lcd_message,
                "ledSettings": led_settings,
                "micVolume": mic_volume,
                "name": name,
                "osdSettings": osd_settings,
                "smartDetectSettings": smart_detect_settings,
                "videoMode": video_mode,
            }
        )

    @property
    def hdr_type(self) -> HdrType | str | None:
        return self._optional("hdrType", open_enum(HdrType))

    @property
    def lcd_message(self) -> LcdMessage | None:
        return self._optional("lcdMessage", decode_lcd_message)

    @property
    def led_settings(self) -> CamerasPatchRequestLedSettings | None:
        return self._optional("ledSettings", CamerasPatchRequestLedSettings.from_raw)

    @property
    def mic_volume(self) -> float | None:
        return self._optional("micVolume")

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def osd_settings(self) -> CamerasPatchRequestOsdSettings | None:
        return self._optional("osdSettings", CamerasPatchRequestOsdSettings.from_raw)

    @property
    def smart_detect_settings(self) -> CamerasPatchRequestSmartDetectSettings | None:
        return self._optional("smartDetectSettings", CamerasPatchRequestSmartDetectSettings.from_raw)

    @property
    def video_mode(self) -> VideoMode | str | None:
        return self._optional("videoMode", open_enum(VideoMode))


class CamerasPatchRequestLedSettings(Model):
    """CamerasPatchRequestLedSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        flood_led: bool | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        welcome_led: bool | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "floodLed": flood_led,
                "isEnabled": is_enabled,
                "welcomeLed": welcome_led,
            }
        )

    @property
    def flood_led(self) -> bool | None:
        return self._optional("floodLed")

    @property
    def is_enabled(self) -> bool | None:
        return self._optional("isEnabled")

    @property
    def welcome_led(self) -> bool | None:
        return self._optional("welcomeLed")


class CamerasPatchRequestOsdSettings(Model):
    """CamerasPatchRequestOsdSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_date_enabled: bool | Unset = UNSET,
        is_debug_enabled: bool | Unset = UNSET,
        is_logo_enabled: bool | Unset = UNSET,
        is_name_enabled: bool | Unset = UNSET,
        overlay_location: OsdOverlayLocation | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "isDateEnabled": is_date_enabled,
                "isDebugEnabled": is_debug_enabled,
                "isLogoEnabled": is_logo_enabled,
                "isNameEnabled": is_name_enabled,
                "overlayLocation": overlay_location,
            }
        )

    @property
    def is_date_enabled(self) -> bool | None:
        return self._optional("isDateEnabled")

    @property
    def is_debug_enabled(self) -> bool | None:
        return self._optional("isDebugEnabled")

    @property
    def is_logo_enabled(self) -> bool | None:
        return self._optional("isLogoEnabled")

    @property
    def is_name_enabled(self) -> bool | None:
        return self._optional("isNameEnabled")

    @property
    def overlay_location(self) -> OsdOverlayLocation | str | None:
        return self._optional("overlayLocation", open_enum(OsdOverlayLocation))


class CamerasPatchRequestSmartDetectSettings(Model):
    """CamerasPatchRequestSmartDetectSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        audio_types: list[AudioType | str] | Unset = UNSET,
        object_types: list[ObjectType | str] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "audioTypes": audio_types,
                "objectTypes": object_types,
            }
        )

    @property
    def audio_types(self) -> list[AudioType | str] | None:
        return self._optional("audioTypes", list_of(open_enum(AudioType)))

    @property
    def object_types(self) -> list[ObjectType | str] | None:
        return self._optional("objectTypes", list_of(open_enum(ObjectType)))


class ChannelQuality(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    PACKAGE = "package"


class Chime(Model):
    """Chime object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        camera_ids: list[str],
        guid: str | None,
        id: str,
        mac: str,
        name: str | None,
        ring_settings: list[RingSettings],
        state: DeviceState | str,
        type: str | None,
        model_key: str = "chime",
    ) -> None:
        super().__init__(
            {
                "cameraIds": camera_ids,
                "guid": guid,
                "id": id,
                "mac": mac,
                "modelKey": model_key,
                "name": name,
                "ringSettings": ring_settings,
                "state": state,
                "type": type,
            }
        )

    @property
    def camera_ids(self) -> list[str]:
        return self._required("cameraIds")

    @property
    def guid(self) -> str | None:
        return self._required("guid")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def mac(self) -> str:
        return self._required("mac")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def name(self) -> str | None:
        return self._required("name")

    @property
    def ring_settings(self) -> list[RingSettings]:
        return self._required("ringSettings", list_of(RingSettings.from_raw))

    @property
    def state(self) -> DeviceState | str:
        return self._required("state", open_enum(DeviceState))

    @property
    def type(self) -> str | None:
        return self._required("type")


class ChimesPatchRequest(Model):
    """ChimesPatchRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        camera_ids: list[str] | Unset = UNSET,
        name: str | Unset = UNSET,
        ring_settings: list[RingSettings] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "cameraIds": camera_ids,
                "name": name,
                "ringSettings": ring_settings,
            }
        )

    @property
    def camera_ids(self) -> list[str] | None:
        return self._optional("cameraIds")

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def ring_settings(self) -> list[RingSettings] | None:
        return self._optional("ringSettings", list_of(RingSettings.from_raw))


class CreatedRtspsStreams(Model):
    """CreatedRtspsStreams object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        high: str | Unset = UNSET,
        low: str | Unset = UNSET,
        medium: str | Unset = UNSET,
        package: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "high": high,
                "low": low,
                "medium": medium,
                "package": package,
            }
        )

    @property
    def high(self) -> str | None:
        return self._optional("high")

    @property
    def low(self) -> str | None:
        return self._optional("low")

    @property
    def medium(self) -> str | None:
        return self._optional("medium")

    @property
    def package(self) -> str | None:
        return self._optional("package")


class DeviceEvent(Model):
    """DeviceEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        item: Any,
        type: str,
    ) -> None:
        super().__init__(
            {
                "item": item,
                "type": type,
            }
        )

    @property
    def item(self) -> Any:
        return self._required("item")

    @property
    def type(self) -> str:
        return self._required("type")


class DeviceState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "CONNECTED"
    CONNECTING = "CONNECTING"
    DISCONNECTED = "DISCONNECTED"


class DoorbellSettings(Model):
    """DoorbellSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        custom_images: list[DoorbellSettingsCustomImage] | Unset = UNSET,
        custom_messages: list[str] | Unset = UNSET,
        default_message_reset_timeout_ms: float | Unset = UNSET,
        default_message_text: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "customImages": custom_images,
                "customMessages": custom_messages,
                "defaultMessageResetTimeoutMs": default_message_reset_timeout_ms,
                "defaultMessageText": default_message_text,
            }
        )

    @property
    def custom_images(self) -> list[DoorbellSettingsCustomImage] | None:
        return self._optional("customImages", list_of(DoorbellSettingsCustomImage.from_raw))

    @property
    def custom_messages(self) -> list[str] | None:
        return self._optional("customMessages")

    @property
    def default_message_reset_timeout_ms(self) -> float | None:
        return self._optional("defaultMessageResetTimeoutMs")

    @property
    def default_message_text(self) -> str | None:
        return self._optional("defaultMessageText")


class DoorbellSettingsCustomImage(Model):
    """DoorbellSettingsCustomImage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        preview: str,
        sprite: str,
    ) -> None:
        super().__init__(
            {
                "preview": preview,
                "sprite": sprite,
            }
        )

    @property
    def preview(self) -> str:
        return self._required("preview")

    @property
    def sprite(self) -> str:
        return self._required("sprite")


def decode_event(raw: Any) -> Event:
    return decode_variant(
        raw,
        "type",
        {
            "alarmHubBatteryConnected": AlarmHubBatteryConnectedEvent,
            "alarmHubBatteryLow": AlarmHubBatteryLowEvent,
            "alarmHubButtonPress": AlarmHubButtonPressEvent,
            "alarmHubDeviceTamper": AlarmHubDeviceTamperEvent,
            "alarmHubEntryClosed": AlarmHubEntryClosedEvent,
            "alarmHubEntryOpened": AlarmHubEntryOpenedEvent,
            "alarmHubGlassBreak": AlarmHubGlassBreakEvent,
            "alarmHubMotion": AlarmHubMotionEvent,
            "alarmHubRelaySwitched": AlarmHubRelaySwitchedEvent,
            "alarmHubSmoke": AlarmHubSmokeEvent,
            "alarmHubTamper": AlarmHubTamperEvent,
            "cameraDigitalInputChanged": CameraDigitalInputChangedEvent,
            "fingerprintIdentified": FingerprintIdentifiedEvent,
            "lightMotion": LightMotionEvent,
            "motion": CameraMotionEvent,
            "nfcCardScanned": NfcCardScannedEvent,
            "relayInputChanged": RelayInputChangedEvent,
            "ring": RingEvent,
            "sensorAlarm": SensorAlarmEvent,
            "sensorBatteryLow": SensorBatteryLowEvent,
            "sensorButtonPressed": SensorButtonPressedEvent,
            "sensorClosed": SensorClosedEvent,
            "sensorCoFault": SensorCoFaultEvent,
            "sensorExtremeValues": SensorExtremeValueEvent,
            "sensorMotion": SensorMotionEvent,
            "sensorOpened": SensorOpenEvent,
            "sensorSmokeBatteryLow": SensorSmokeBatteryLowEvent,
            "sensorSmokeEndOfLife": SensorSmokeEndOfLifeEvent,
            "sensorSmokeFault": SensorSmokeFaultEvent,
            "sensorSmokeNeedsCleaning": SensorSmokeNeedsCleaningEvent,
            "sensorSmokeTest": SensorSmokeTestEvent,
            "sensorTamper": SensorTamperEvent,
            "sensorVape": SensorVapeEvent,
            "sensorWaterLeak": SensorWaterLeakEvent,
            "smartAudioDetect": CameraSmartDetectAudioEvent,
            "smartDetectLine": CameraSmartDetectLineEvent,
            "smartDetectLoiterZone": CameraSmartDetectLoiterEvent,
            "smartDetectZone": CameraSmartDetectZoneEvent,
        },
    )


class EventAdd(Model):
    """EventAdd object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        item: Event,
        type: str = "add",
    ) -> None:
        super().__init__(
            {
                "item": item,
                "type": type,
            }
        )

    @property
    def item(self) -> Event:
        return self._required("item", decode_event)

    @property
    def type(self) -> str:
        return self._required("type")


class EventUpdate(Model):
    """EventUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        item: Event,
        type: str = "update",
    ) -> None:
        super().__init__(
            {
                "item": item,
                "type": type,
            }
        )

    @property
    def item(self) -> Event:
        return self._required("item", decode_event)

    @property
    def type(self) -> str:
        return self._required("type")


class ExistingRtspsStreams(Model):
    """ExistingRtspsStreams object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        high: str | None | Unset = UNSET,
        low: str | None | Unset = UNSET,
        medium: str | None | Unset = UNSET,
        package: str | None | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "high": high,
                "low": low,
                "medium": medium,
                "package": package,
            }
        )

    @property
    def high(self) -> str | None:
        return self._optional("high")

    @property
    def low(self) -> str | None:
        return self._optional("low")

    @property
    def medium(self) -> str | None:
        return self._optional("medium")

    @property
    def package(self) -> str | None:
        return self._optional("package")


class ExternalArmProfile(Model):
    """ExternalArmProfile object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        alarm_ids: list[str],
        created_at: str,
        id: str,
        state: ExternalArmProfileState | str,
        title: str,
        activation_delay: float | Unset = UNSET,
        active_breach_id: float | Unset = UNSET,
        arms_without_pin: bool | Unset = UNSET,
        created_by: str | Unset = UNSET,
        deactivation_delay: float | Unset = UNSET,
        has_pin: bool | Unset = UNSET,
        schedule: ExternalArmProfileSchedule | Unset = UNSET,
        skips_pin_lockout: bool | Unset = UNSET,
        state_promotion_due_at: str | Unset = UNSET,
        state_set_at: str | Unset = UNSET,
        updated_at: str | Unset = UNSET,
        updated_by: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "activation_delay": activation_delay,
                "active_breach_id": active_breach_id,
                "alarm_ids": alarm_ids,
                "arms_without_pin": arms_without_pin,
                "created_at": created_at,
                "created_by": created_by,
                "deactivation_delay": deactivation_delay,
                "has_pin": has_pin,
                "id": id,
                "schedule": schedule,
                "skips_pin_lockout": skips_pin_lockout,
                "state": state,
                "state_promotion_due_at": state_promotion_due_at,
                "state_set_at": state_set_at,
                "title": title,
                "updated_at": updated_at,
                "updated_by": updated_by,
            }
        )

    @property
    def activation_delay(self) -> float | None:
        return self._optional("activation_delay")

    @property
    def active_breach_id(self) -> float | None:
        return self._optional("active_breach_id")

    @property
    def alarm_ids(self) -> list[str]:
        return self._required("alarm_ids")

    @property
    def arms_without_pin(self) -> bool | None:
        return self._optional("arms_without_pin")

    @property
    def created_at(self) -> str:
        return self._required("created_at")

    @property
    def created_by(self) -> str | None:
        return self._optional("created_by")

    @property
    def deactivation_delay(self) -> float | None:
        return self._optional("deactivation_delay")

    @property
    def has_pin(self) -> bool | None:
        return self._optional("has_pin")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def schedule(self) -> ExternalArmProfileSchedule | None:
        return self._optional("schedule", ExternalArmProfileSchedule.from_raw)

    @property
    def skips_pin_lockout(self) -> bool | None:
        return self._optional("skips_pin_lockout")

    @property
    def state(self) -> ExternalArmProfileState | str:
        return self._required("state", open_enum(ExternalArmProfileState))

    @property
    def state_promotion_due_at(self) -> str | None:
        return self._optional("state_promotion_due_at")

    @property
    def state_set_at(self) -> str | None:
        return self._optional("state_set_at")

    @property
    def title(self) -> str:
        return self._required("title")

    @property
    def updated_at(self) -> str | None:
        return self._optional("updated_at")

    @property
    def updated_by(self) -> str | None:
        return self._optional("updated_by")


def decode_external_arm_profile_day(raw: Any) -> ExternalArmProfileDay:
    return decode_variant(
        raw, "type", {"all_day": ExternalArmProfileDayAllDay, "intervals": ExternalArmProfileDayIntervals}
    )


class ExternalArmProfileDayAllDay(Model):
    """ExternalArmProfileDayAllDay object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "all_day",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class ExternalArmProfileDayIntervals(Model):
    """ExternalArmProfileDayIntervals object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        entries: list[ExternalArmProfileDayIntervalsEntry],
        type: str = "intervals",
    ) -> None:
        super().__init__(
            {
                "entries": entries,
                "type": type,
            }
        )

    @property
    def entries(self) -> list[ExternalArmProfileDayIntervalsEntry]:
        return self._required("entries", list_of(ExternalArmProfileDayIntervalsEntry.from_raw))

    @property
    def type(self) -> str:
        return self._required("type")


class ExternalArmProfileDayIntervalsEntry(Model):
    """ExternalArmProfileDayIntervalsEntry object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        end: ExternalArmProfileDayIntervalsEntryEnd,
        start: ExternalArmProfileDayIntervalsEntryStart,
    ) -> None:
        super().__init__(
            {
                "end": end,
                "start": start,
            }
        )

    @property
    def end(self) -> ExternalArmProfileDayIntervalsEntryEnd:
        return self._required("end", ExternalArmProfileDayIntervalsEntryEnd.from_raw)

    @property
    def start(self) -> ExternalArmProfileDayIntervalsEntryStart:
        return self._required("start", ExternalArmProfileDayIntervalsEntryStart.from_raw)


class ExternalArmProfileDayIntervalsEntryEnd(Model):
    """ExternalArmProfileDayIntervalsEntryEnd object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        hour: float,
        minute: float,
    ) -> None:
        super().__init__(
            {
                "hour": hour,
                "minute": minute,
            }
        )

    @property
    def hour(self) -> float:
        return self._required("hour")

    @property
    def minute(self) -> float:
        return self._required("minute")


class ExternalArmProfileDayIntervalsEntryStart(Model):
    """ExternalArmProfileDayIntervalsEntryStart object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        hour: float,
        minute: float,
    ) -> None:
        super().__init__(
            {
                "hour": hour,
                "minute": minute,
            }
        )

    @property
    def hour(self) -> float:
        return self._required("hour")

    @property
    def minute(self) -> float:
        return self._required("minute")


def decode_external_arm_profile_day_patch(raw: Any) -> ExternalArmProfileDayPatch:
    return decode_variant(
        raw, "type", {"all_day": ExternalArmProfileDayPatchAllDay, "intervals": ExternalArmProfileDayPatchIntervals}
    )


class ExternalArmProfileDayPatchAllDay(Model):
    """ExternalArmProfileDayPatchAllDay object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "all_day",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class ExternalArmProfileDayPatchIntervals(Model):
    """ExternalArmProfileDayPatchIntervals object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        entries: list[ExternalArmProfileDayPatchIntervalsEntry],
        type: str = "intervals",
    ) -> None:
        super().__init__(
            {
                "entries": entries,
                "type": type,
            }
        )

    @property
    def entries(self) -> list[ExternalArmProfileDayPatchIntervalsEntry]:
        return self._required("entries", list_of(ExternalArmProfileDayPatchIntervalsEntry.from_raw))

    @property
    def type(self) -> str:
        return self._required("type")


class ExternalArmProfileDayPatchIntervalsEntry(Model):
    """ExternalArmProfileDayPatchIntervalsEntry object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        end: ExternalArmProfileDayPatchIntervalsEntryEnd,
        start: ExternalArmProfileDayPatchIntervalsEntryStart,
    ) -> None:
        super().__init__(
            {
                "end": end,
                "start": start,
            }
        )

    @property
    def end(self) -> ExternalArmProfileDayPatchIntervalsEntryEnd:
        return self._required("end", ExternalArmProfileDayPatchIntervalsEntryEnd.from_raw)

    @property
    def start(self) -> ExternalArmProfileDayPatchIntervalsEntryStart:
        return self._required("start", ExternalArmProfileDayPatchIntervalsEntryStart.from_raw)


class ExternalArmProfileDayPatchIntervalsEntryEnd(Model):
    """ExternalArmProfileDayPatchIntervalsEntryEnd object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        hour: float,
        minute: float,
    ) -> None:
        super().__init__(
            {
                "hour": hour,
                "minute": minute,
            }
        )

    @property
    def hour(self) -> float:
        return self._required("hour")

    @property
    def minute(self) -> float:
        return self._required("minute")


class ExternalArmProfileDayPatchIntervalsEntryStart(Model):
    """ExternalArmProfileDayPatchIntervalsEntryStart object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        hour: int,
        minute: int,
    ) -> None:
        super().__init__(
            {
                "hour": hour,
                "minute": minute,
            }
        )

    @property
    def hour(self) -> int:
        return self._required("hour")

    @property
    def minute(self) -> int:
        return self._required("minute")


def decode_external_arm_profile_day_request(raw: Any) -> ExternalArmProfileDayRequest:
    return decode_variant(
        raw, "type", {"all_day": ExternalArmProfileDayRequestAllDay, "intervals": ExternalArmProfileDayRequestIntervals}
    )


class ExternalArmProfileDayRequestAllDay(Model):
    """ExternalArmProfileDayRequestAllDay object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "all_day",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class ExternalArmProfileDayRequestIntervals(Model):
    """ExternalArmProfileDayRequestIntervals object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        entries: list[ExternalArmProfileDayRequestIntervalsEntry],
        type: str = "intervals",
    ) -> None:
        super().__init__(
            {
                "entries": entries,
                "type": type,
            }
        )

    @property
    def entries(self) -> list[ExternalArmProfileDayRequestIntervalsEntry]:
        return self._required("entries", list_of(ExternalArmProfileDayRequestIntervalsEntry.from_raw))

    @property
    def type(self) -> str:
        return self._required("type")


class ExternalArmProfileDayRequestIntervalsEntry(Model):
    """ExternalArmProfileDayRequestIntervalsEntry object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        end: ExternalArmProfileDayRequestIntervalsEntryEnd,
        start: ExternalArmProfileDayRequestIntervalsEntryStart,
    ) -> None:
        super().__init__(
            {
                "end": end,
                "start": start,
            }
        )

    @property
    def end(self) -> ExternalArmProfileDayRequestIntervalsEntryEnd:
        return self._required("end", ExternalArmProfileDayRequestIntervalsEntryEnd.from_raw)

    @property
    def start(self) -> ExternalArmProfileDayRequestIntervalsEntryStart:
        return self._required("start", ExternalArmProfileDayRequestIntervalsEntryStart.from_raw)


class ExternalArmProfileDayRequestIntervalsEntryEnd(Model):
    """ExternalArmProfileDayRequestIntervalsEntryEnd object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        hour: float,
        minute: float,
    ) -> None:
        super().__init__(
            {
                "hour": hour,
                "minute": minute,
            }
        )

    @property
    def hour(self) -> float:
        return self._required("hour")

    @property
    def minute(self) -> float:
        return self._required("minute")


class ExternalArmProfileDayRequestIntervalsEntryStart(Model):
    """ExternalArmProfileDayRequestIntervalsEntryStart object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        hour: int,
        minute: int,
    ) -> None:
        super().__init__(
            {
                "hour": hour,
                "minute": minute,
            }
        )

    @property
    def hour(self) -> int:
        return self._required("hour")

    @property
    def minute(self) -> int:
        return self._required("minute")


class ExternalArmProfilePatch(Model):
    """ExternalArmProfilePatch object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        activation_delay: int | None | Unset = UNSET,
        alarm_ids: list[str] | None | Unset = UNSET,
        deactivation_delay: int | None | Unset = UNSET,
        pin_code: str | None | Unset = UNSET,
        pin_codes: list[ExternalArmProfilePatchPinCode] | None | Unset = UNSET,
        schedule: ExternalArmProfilePatchSchedule | None | Unset = UNSET,
        title: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "activation_delay": activation_delay,
                "alarm_ids": alarm_ids,
                "deactivation_delay": deactivation_delay,
                "pin_code": pin_code,
                "pin_codes": pin_codes,
                "schedule": schedule,
                "title": title,
            }
        )

    @property
    def activation_delay(self) -> int | None:
        return self._optional("activation_delay")

    @property
    def alarm_ids(self) -> list[str] | None:
        return self._optional("alarm_ids")

    @property
    def deactivation_delay(self) -> int | None:
        return self._optional("deactivation_delay")

    @property
    def pin_code(self) -> str | None:
        return self._optional("pin_code")

    @property
    def pin_codes(self) -> list[ExternalArmProfilePatchPinCode] | None:
        return self._optional("pin_codes", list_of(ExternalArmProfilePatchPinCode.from_raw))

    @property
    def schedule(self) -> ExternalArmProfilePatchSchedule | None:
        return self._optional("schedule", ExternalArmProfilePatchSchedule.from_raw)

    @property
    def title(self) -> str | None:
        return self._optional("title")


class ExternalArmProfilePatchPinCode(Model):
    """ExternalArmProfilePatchPinCode object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        code: str,
        title: str,
    ) -> None:
        super().__init__(
            {
                "code": code,
                "title": title,
            }
        )

    @property
    def code(self) -> str:
        return self._required("code")

    @property
    def title(self) -> str:
        return self._required("title")


class ExternalArmProfilePatchSchedule(Model):
    """ExternalArmProfilePatchSchedule object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        fri: ExternalArmProfileDayPatch | Unset = UNSET,
        mon: ExternalArmProfileDayPatch | Unset = UNSET,
        sat: ExternalArmProfileDayPatch | Unset = UNSET,
        sun: ExternalArmProfileDayPatch | Unset = UNSET,
        thu: ExternalArmProfileDayPatch | Unset = UNSET,
        tue: ExternalArmProfileDayPatch | Unset = UNSET,
        wed: ExternalArmProfileDayPatch | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "fri": fri,
                "mon": mon,
                "sat": sat,
                "sun": sun,
                "thu": thu,
                "tue": tue,
                "wed": wed,
            }
        )

    @property
    def fri(self) -> ExternalArmProfileDayPatch | None:
        return self._optional("fri", decode_external_arm_profile_day_patch)

    @property
    def mon(self) -> ExternalArmProfileDayPatch | None:
        return self._optional("mon", decode_external_arm_profile_day_patch)

    @property
    def sat(self) -> ExternalArmProfileDayPatch | None:
        return self._optional("sat", decode_external_arm_profile_day_patch)

    @property
    def sun(self) -> ExternalArmProfileDayPatch | None:
        return self._optional("sun", decode_external_arm_profile_day_patch)

    @property
    def thu(self) -> ExternalArmProfileDayPatch | None:
        return self._optional("thu", decode_external_arm_profile_day_patch)

    @property
    def tue(self) -> ExternalArmProfileDayPatch | None:
        return self._optional("tue", decode_external_arm_profile_day_patch)

    @property
    def wed(self) -> ExternalArmProfileDayPatch | None:
        return self._optional("wed", decode_external_arm_profile_day_patch)


class ExternalArmProfileRequest(Model):
    """ExternalArmProfileRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        title: str,
        activation_delay: int | Unset = UNSET,
        alarm_ids: list[str] | Unset = UNSET,
        deactivation_delay: int | Unset = UNSET,
        pin_code: str | None | Unset = UNSET,
        pin_codes: list[ExternalArmProfileRequestPinCode] | None | Unset = UNSET,
        schedule: ExternalArmProfileRequestSchedule | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "activation_delay": activation_delay,
                "alarm_ids": alarm_ids,
                "deactivation_delay": deactivation_delay,
                "pin_code": pin_code,
                "pin_codes": pin_codes,
                "schedule": schedule,
                "title": title,
            }
        )

    @property
    def activation_delay(self) -> int | None:
        return self._optional("activation_delay")

    @property
    def alarm_ids(self) -> list[str] | None:
        return self._optional("alarm_ids")

    @property
    def deactivation_delay(self) -> int | None:
        return self._optional("deactivation_delay")

    @property
    def pin_code(self) -> str | None:
        return self._optional("pin_code")

    @property
    def pin_codes(self) -> list[ExternalArmProfileRequestPinCode] | None:
        return self._optional("pin_codes", list_of(ExternalArmProfileRequestPinCode.from_raw))

    @property
    def schedule(self) -> ExternalArmProfileRequestSchedule | None:
        return self._optional("schedule", ExternalArmProfileRequestSchedule.from_raw)

    @property
    def title(self) -> str:
        return self._required("title")


class ExternalArmProfileRequestPinCode(Model):
    """ExternalArmProfileRequestPinCode object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        code: str,
        title: str,
    ) -> None:
        super().__init__(
            {
                "code": code,
                "title": title,
            }
        )

    @property
    def code(self) -> str:
        return self._required("code")

    @property
    def title(self) -> str:
        return self._required("title")


class ExternalArmProfileRequestSchedule(Model):
    """ExternalArmProfileRequestSchedule object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        fri: ExternalArmProfileDayRequest | Unset = UNSET,
        mon: ExternalArmProfileDayRequest | Unset = UNSET,
        sat: ExternalArmProfileDayRequest | Unset = UNSET,
        sun: ExternalArmProfileDayRequest | Unset = UNSET,
        thu: ExternalArmProfileDayRequest | Unset = UNSET,
        tue: ExternalArmProfileDayRequest | Unset = UNSET,
        wed: ExternalArmProfileDayRequest | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "fri": fri,
                "mon": mon,
                "sat": sat,
                "sun": sun,
                "thu": thu,
                "tue": tue,
                "wed": wed,
            }
        )

    @property
    def fri(self) -> ExternalArmProfileDayRequest | None:
        return self._optional("fri", decode_external_arm_profile_day_request)

    @property
    def mon(self) -> ExternalArmProfileDayRequest | None:
        return self._optional("mon", decode_external_arm_profile_day_request)

    @property
    def sat(self) -> ExternalArmProfileDayRequest | None:
        return self._optional("sat", decode_external_arm_profile_day_request)

    @property
    def sun(self) -> ExternalArmProfileDayRequest | None:
        return self._optional("sun", decode_external_arm_profile_day_request)

    @property
    def thu(self) -> ExternalArmProfileDayRequest | None:
        return self._optional("thu", decode_external_arm_profile_day_request)

    @property
    def tue(self) -> ExternalArmProfileDayRequest | None:
        return self._optional("tue", decode_external_arm_profile_day_request)

    @property
    def wed(self) -> ExternalArmProfileDayRequest | None:
        return self._optional("wed", decode_external_arm_profile_day_request)


class ExternalArmProfileSchedule(Model):
    """ExternalArmProfileSchedule object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        fri: ExternalArmProfileDay | Unset = UNSET,
        mon: ExternalArmProfileDay | Unset = UNSET,
        sat: ExternalArmProfileDay | Unset = UNSET,
        sun: ExternalArmProfileDay | Unset = UNSET,
        thu: ExternalArmProfileDay | Unset = UNSET,
        tue: ExternalArmProfileDay | Unset = UNSET,
        wed: ExternalArmProfileDay | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "fri": fri,
                "mon": mon,
                "sat": sat,
                "sun": sun,
                "thu": thu,
                "tue": tue,
                "wed": wed,
            }
        )

    @property
    def fri(self) -> ExternalArmProfileDay | None:
        return self._optional("fri", decode_external_arm_profile_day)

    @property
    def mon(self) -> ExternalArmProfileDay | None:
        return self._optional("mon", decode_external_arm_profile_day)

    @property
    def sat(self) -> ExternalArmProfileDay | None:
        return self._optional("sat", decode_external_arm_profile_day)

    @property
    def sun(self) -> ExternalArmProfileDay | None:
        return self._optional("sun", decode_external_arm_profile_day)

    @property
    def thu(self) -> ExternalArmProfileDay | None:
        return self._optional("thu", decode_external_arm_profile_day)

    @property
    def tue(self) -> ExternalArmProfileDay | None:
        return self._optional("tue", decode_external_arm_profile_day)

    @property
    def wed(self) -> ExternalArmProfileDay | None:
        return self._optional("wed", decode_external_arm_profile_day)


class ExternalArmProfileState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    BREACHED = "breached"
    BREACHING = "breaching"
    ARMED = "armed"
    DISARMED = "disarmed"
    ARMING = "arming"


class FileSchema(Model):
    """FileSchema object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: str,
        path: str,
        type: AssetFileType | str,
        original_name: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "name": name,
                "originalName": original_name,
                "path": path,
                "type": type,
            }
        )

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def original_name(self) -> str | None:
        return self._optional("originalName")

    @property
    def path(self) -> str:
        return self._required("path")

    @property
    def type(self) -> AssetFileType | str:
        return self._required("type", open_enum(AssetFileType))


class FingerprintIdentifiedEvent(Model):
    """FingerprintIdentifiedEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        metadata: FingerprintMetadata,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "fingerprintIdentified",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> FingerprintMetadata:
        return self._required("metadata", FingerprintMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class FingerprintMetadata(Model):
    """FingerprintMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        fingerprint: FingerprintMetadataFingerprint,
    ) -> None:
        super().__init__(
            {
                "fingerprint": fingerprint,
            }
        )

    @property
    def fingerprint(self) -> FingerprintMetadataFingerprint:
        return self._required("fingerprint", FingerprintMetadataFingerprint.from_raw)


class FingerprintMetadataFingerprint(Model):
    """FingerprintMetadataFingerprint object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ulp_id: str | None,
    ) -> None:
        super().__init__(
            {
                "ulpId": ulp_id,
            }
        )

    @property
    def ulp_id(self) -> str | None:
        return self._required("ulpId")


class Fob(Model):
    """Fob object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        arm_control_settings: FobArmControlSettings,
        away_state: FobAwayState | str,
        button_labels: FobButtonLabels | str,
        feature_flags: FobFeatureFlags,
        guid: str | None,
        id: str,
        keypad_settings: FobKeypadSettings,
        mac: str,
        name: str | None,
        state: DeviceState | str,
        type: str | None,
        wireless_connection_state: WirelessConnectionState,
        model_key: str = "fob",
    ) -> None:
        super().__init__(
            {
                "armControlSettings": arm_control_settings,
                "awayState": away_state,
                "buttonLabels": button_labels,
                "featureFlags": feature_flags,
                "guid": guid,
                "id": id,
                "keypadSettings": keypad_settings,
                "mac": mac,
                "modelKey": model_key,
                "name": name,
                "state": state,
                "type": type,
                "wirelessConnectionState": wireless_connection_state,
            }
        )

    @property
    def arm_control_settings(self) -> FobArmControlSettings:
        return self._required("armControlSettings", FobArmControlSettings.from_raw)

    @property
    def away_state(self) -> FobAwayState | str:
        return self._required("awayState", open_enum(FobAwayState))

    @property
    def button_labels(self) -> FobButtonLabels | str:
        return self._required("buttonLabels", open_enum(FobButtonLabels))

    @property
    def feature_flags(self) -> FobFeatureFlags:
        return self._required("featureFlags", FobFeatureFlags.from_raw)

    @property
    def guid(self) -> str | None:
        return self._required("guid")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def keypad_settings(self) -> FobKeypadSettings:
        return self._required("keypadSettings", FobKeypadSettings.from_raw)

    @property
    def mac(self) -> str:
        return self._required("mac")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def name(self) -> str | None:
        return self._required("name")

    @property
    def state(self) -> DeviceState | str:
        return self._required("state", open_enum(DeviceState))

    @property
    def type(self) -> str | None:
        return self._required("type")

    @property
    def wireless_connection_state(self) -> WirelessConnectionState:
        return self._required("wirelessConnectionState", WirelessConnectionState.from_raw)


class FobArmControlSettings(Model):
    """FobArmControlSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        arm_profile_id: str | None,
        enabled: bool,
        night_profile_id: str | None,
    ) -> None:
        super().__init__(
            {
                "armProfileId": arm_profile_id,
                "enabled": enabled,
                "nightProfileId": night_profile_id,
            }
        )

    @property
    def arm_profile_id(self) -> str | None:
        return self._required("armProfileId")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def night_profile_id(self) -> str | None:
        return self._required("nightProfileId")


class FobAwayState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ONLINE = "ONLINE"
    RECENTLY_SEEN = "RECENTLY_SEEN"
    NO_RECENT_HEARTBEAT = "NO_RECENT_HEARTBEAT"
    DEVICE_LOST = "DEVICE_LOST"


class FobButton(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    FUNCTION = "function"
    ALARM_HUB_BUTTON = "alarmHubButton"
    ARM = "arm"
    DISARM = "disarm"
    NIGHT = "night"
    PANIC = "panic"
    LEFT = "left"
    RIGHT = "right"
    INPUT1 = "input1"
    INPUT2 = "input2"
    MAIN = "main"


class FobButtonLabels(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SECURITY_ACTIONS = "securityActions"
    POSITION_HINT = "positionHint"


class FobFeatureFlags(Model):
    """FobFeatureFlags object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        buttons: list[FobButton | str],
        has_keypad: bool,
    ) -> None:
        super().__init__(
            {
                "buttons": buttons,
                "hasKeypad": has_keypad,
            }
        )

    @property
    def buttons(self) -> list[FobButton | str]:
        return self._required("buttons", list_of(open_enum(FobButton)))

    @property
    def has_keypad(self) -> bool:
        return self._required("hasKeypad")


class FobKeypadSettings(Model):
    """FobKeypadSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        arm_indicator_brightness: int,
        arm_indicator_enabled: bool,
        arm_indicator_interval: int,
        beep_enabled: bool,
        beep_volume: int,
        night_indicator_brightness: int,
        night_indicator_enabled: bool,
        night_indicator_interval: int,
    ) -> None:
        super().__init__(
            {
                "armIndicatorBrightness": arm_indicator_brightness,
                "armIndicatorEnabled": arm_indicator_enabled,
                "armIndicatorInterval": arm_indicator_interval,
                "beepEnabled": beep_enabled,
                "beepVolume": beep_volume,
                "nightIndicatorBrightness": night_indicator_brightness,
                "nightIndicatorEnabled": night_indicator_enabled,
                "nightIndicatorInterval": night_indicator_interval,
            }
        )

    @property
    def arm_indicator_brightness(self) -> int:
        return self._required("armIndicatorBrightness")

    @property
    def arm_indicator_enabled(self) -> bool:
        return self._required("armIndicatorEnabled")

    @property
    def arm_indicator_interval(self) -> int:
        return self._required("armIndicatorInterval")

    @property
    def beep_enabled(self) -> bool:
        return self._required("beepEnabled")

    @property
    def beep_volume(self) -> int:
        return self._required("beepVolume")

    @property
    def night_indicator_brightness(self) -> int:
        return self._required("nightIndicatorBrightness")

    @property
    def night_indicator_enabled(self) -> bool:
        return self._required("nightIndicatorEnabled")

    @property
    def night_indicator_interval(self) -> int:
        return self._required("nightIndicatorInterval")


class FobsPatchRequest(Model):
    """FobsPatchRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "name": name,
            }
        )

    @property
    def name(self) -> str | None:
        return self._optional("name")


class ForceHighQuality(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    TRUE = "true"
    FALSE = "false"


class GetMetaInfoResponse(Model):
    """GetMetaInfoResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        application_version: str,
    ) -> None:
        super().__init__(
            {
                "applicationVersion": application_version,
            }
        )

    @property
    def application_version(self) -> str:
        return self._required("applicationVersion")


def decode_get_subscribe_events_response(raw: Any) -> GetSubscribeEventsResponse:
    return decode_variant(raw, "type", {"add": EventAdd, "update": EventUpdate})


class GlassBreakSettings(Model):
    """GlassBreakSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_enabled: bool | Unset = UNSET,
        sensitivity: float | Unset = UNSET,
        sensitivity_when_armed: float | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "isEnabled": is_enabled,
                "sensitivity": sensitivity,
                "sensitivityWhenArmed": sensitivity_when_armed,
            }
        )

    @property
    def is_enabled(self) -> bool | None:
        return self._optional("isEnabled")

    @property
    def sensitivity(self) -> float | None:
        return self._optional("sensitivity")

    @property
    def sensitivity_when_armed(self) -> float | None:
        return self._optional("sensitivityWhenArmed")


class HdrType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    AUTO = "auto"
    ON = "on"
    OFF = "off"


class HumiditySettings(Model):
    """HumiditySettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        high_threshold: float | None | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        low_threshold: float | None | Unset = UNSET,
        margin: float | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "highThreshold": high_threshold,
                "isEnabled": is_enabled,
                "lowThreshold": low_threshold,
                "margin": margin,
            }
        )

    @property
    def high_threshold(self) -> float | None:
        return self._optional("highThreshold")

    @property
    def is_enabled(self) -> bool | None:
        return self._optional("isEnabled")

    @property
    def low_threshold(self) -> float | None:
        return self._optional("lowThreshold")

    @property
    def margin(self) -> float | None:
        return self._optional("margin")


def decode_lcd_message(raw: Any) -> LcdMessage:
    return decode_variant(
        raw,
        "type",
        {
            "CUSTOM_MESSAGE": LcdMessageCustomMessage,
            "DO_NOT_DISTURB": LcdMessageDoNotDisturb,
            "IMAGE": LcdMessageImage,
            "LEAVE_PACKAGE_AT_DOOR": LcdMessageLeavePackageAtDoor,
        },
    )


class LcdMessageCustomMessage(Model):
    """LcdMessageCustomMessage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
        reset_at: float | None | Unset = UNSET,
        type: str = "CUSTOM_MESSAGE",
    ) -> None:
        super().__init__(
            {
                "resetAt": reset_at,
                "text": text,
                "type": type,
            }
        )

    @property
    def reset_at(self) -> float | None:
        return self._optional("resetAt")

    @property
    def text(self) -> str:
        return self._required("text")

    @property
    def type(self) -> str:
        return self._required("type")


class LcdMessageDoNotDisturb(Model):
    """LcdMessageDoNotDisturb object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        reset_at: float | None | Unset = UNSET,
        type: str = "DO_NOT_DISTURB",
    ) -> None:
        super().__init__(
            {
                "resetAt": reset_at,
                "type": type,
            }
        )

    @property
    def reset_at(self) -> float | None:
        return self._optional("resetAt")

    @property
    def type(self) -> str:
        return self._required("type")


class LcdMessageImage(Model):
    """LcdMessageImage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
        reset_at: float | None | Unset = UNSET,
        type: str = "IMAGE",
    ) -> None:
        super().__init__(
            {
                "resetAt": reset_at,
                "text": text,
                "type": type,
            }
        )

    @property
    def reset_at(self) -> float | None:
        return self._optional("resetAt")

    @property
    def text(self) -> str:
        return self._required("text")

    @property
    def type(self) -> str:
        return self._required("type")


class LcdMessageLeavePackageAtDoor(Model):
    """LcdMessageLeavePackageAtDoor object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        reset_at: float | None | Unset = UNSET,
        type: str = "LEAVE_PACKAGE_AT_DOOR",
    ) -> None:
        super().__init__(
            {
                "resetAt": reset_at,
                "type": type,
            }
        )

    @property
    def reset_at(self) -> float | None:
        return self._optional("resetAt")

    @property
    def type(self) -> str:
        return self._required("type")


class LcdMessageUnion(Model):
    """LcdMessageUnion object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        reset_at: float | None | Unset = UNSET,
        text: str | Unset = UNSET,
        type: LcdMessageUnionType | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "resetAt": reset_at,
                "text": text,
                "type": type,
            }
        )

    @property
    def reset_at(self) -> float | None:
        return self._optional("resetAt")

    @property
    def text(self) -> str | None:
        return self._optional("text")

    @property
    def type(self) -> LcdMessageUnionType | str | None:
        return self._optional("type", open_enum(LcdMessageUnionType))


class LcdMessageUnionType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    LEAVE_PACKAGE_AT_DOOR = "LEAVE_PACKAGE_AT_DOOR"
    DO_NOT_DISTURB = "DO_NOT_DISTURB"
    CUSTOM_MESSAGE = "CUSTOM_MESSAGE"
    IMAGE = "IMAGE"


class LeakSettings(Model):
    """LeakSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_external_enabled: bool | Unset = UNSET,
        is_internal_enabled: bool | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "isExternalEnabled": is_external_enabled,
                "isInternalEnabled": is_internal_enabled,
            }
        )

    @property
    def is_external_enabled(self) -> bool | None:
        return self._optional("isExternalEnabled")

    @property
    def is_internal_enabled(self) -> bool | None:
        return self._optional("isInternalEnabled")


class LedSettings(Model):
    """LedSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        flood_led: bool,
        is_enabled: bool,
        welcome_led: bool,
    ) -> None:
        super().__init__(
            {
                "floodLed": flood_led,
                "isEnabled": is_enabled,
                "welcomeLed": welcome_led,
            }
        )

    @property
    def flood_led(self) -> bool:
        return self._required("floodLed")

    @property
    def is_enabled(self) -> bool:
        return self._required("isEnabled")

    @property
    def welcome_led(self) -> bool:
        return self._required("welcomeLed")


class Light(Model):
    """Light object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        camera: str | None,
        guid: str | None,
        id: str,
        is_dark: bool,
        is_light_force_enabled: bool,
        is_light_on: bool,
        is_pir_motion_detected: bool,
        last_motion: float | None,
        light_device_settings: LightDeviceSettings,
        light_mode_settings: LightModeSettings,
        mac: str,
        name: str | None,
        state: DeviceState | str,
        type: str | None,
        model_key: str = "light",
    ) -> None:
        super().__init__(
            {
                "camera": camera,
                "guid": guid,
                "id": id,
                "isDark": is_dark,
                "isLightForceEnabled": is_light_force_enabled,
                "isLightOn": is_light_on,
                "isPirMotionDetected": is_pir_motion_detected,
                "lastMotion": last_motion,
                "lightDeviceSettings": light_device_settings,
                "lightModeSettings": light_mode_settings,
                "mac": mac,
                "modelKey": model_key,
                "name": name,
                "state": state,
                "type": type,
            }
        )

    @property
    def camera(self) -> str | None:
        return self._required("camera")

    @property
    def guid(self) -> str | None:
        return self._required("guid")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def is_dark(self) -> bool:
        return self._required("isDark")

    @property
    def is_light_force_enabled(self) -> bool:
        return self._required("isLightForceEnabled")

    @property
    def is_light_on(self) -> bool:
        return self._required("isLightOn")

    @property
    def is_pir_motion_detected(self) -> bool:
        return self._required("isPirMotionDetected")

    @property
    def last_motion(self) -> float | None:
        return self._required("lastMotion")

    @property
    def light_device_settings(self) -> LightDeviceSettings:
        return self._required("lightDeviceSettings", LightDeviceSettings.from_raw)

    @property
    def light_mode_settings(self) -> LightModeSettings:
        return self._required("lightModeSettings", LightModeSettings.from_raw)

    @property
    def mac(self) -> str:
        return self._required("mac")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def name(self) -> str | None:
        return self._required("name")

    @property
    def state(self) -> DeviceState | str:
        return self._required("state", open_enum(DeviceState))

    @property
    def type(self) -> str | None:
        return self._required("type")


class LightDeviceSettings(Model):
    """LightDeviceSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_indicator_enabled: bool | Unset = UNSET,
        led_level: float | Unset = UNSET,
        pir_duration: float | Unset = UNSET,
        pir_sensitivity: float | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "isIndicatorEnabled": is_indicator_enabled,
                "ledLevel": led_level,
                "pirDuration": pir_duration,
                "pirSensitivity": pir_sensitivity,
            }
        )

    @property
    def is_indicator_enabled(self) -> bool | None:
        return self._optional("isIndicatorEnabled")

    @property
    def led_level(self) -> float | None:
        return self._optional("ledLevel")

    @property
    def pir_duration(self) -> float | None:
        return self._optional("pirDuration")

    @property
    def pir_sensitivity(self) -> float | None:
        return self._optional("pirSensitivity")


class LightModeSettings(Model):
    """LightModeSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        enable_at: str | Unset = UNSET,
        mode: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "enableAt": enable_at,
                "mode": mode,
            }
        )

    @property
    def enable_at(self) -> str | None:
        return self._optional("enableAt")

    @property
    def mode(self) -> str | None:
        return self._optional("mode")


class LightMotionEvent(Model):
    """LightMotionEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        model_key: str = "event",
        type: str = "lightMotion",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "id": id,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class LightSettings(Model):
    """LightSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        high_threshold: float | None | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        low_threshold: float | None | Unset = UNSET,
        margin: float | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "highThreshold": high_threshold,
                "isEnabled": is_enabled,
                "lowThreshold": low_threshold,
                "margin": margin,
            }
        )

    @property
    def high_threshold(self) -> float | None:
        return self._optional("highThreshold")

    @property
    def is_enabled(self) -> bool | None:
        return self._optional("isEnabled")

    @property
    def low_threshold(self) -> float | None:
        return self._optional("lowThreshold")

    @property
    def margin(self) -> float | None:
        return self._optional("margin")


class LightsPatchRequest(Model):
    """LightsPatchRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_light_force_enabled: bool | Unset = UNSET,
        light_device_settings: LightDeviceSettings | Unset = UNSET,
        light_mode_settings: LightModeSettings | Unset = UNSET,
        name: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "isLightForceEnabled": is_light_force_enabled,
                "lightDeviceSettings": light_device_settings,
                "lightModeSettings": light_mode_settings,
                "name": name,
            }
        )

    @property
    def is_light_force_enabled(self) -> bool | None:
        return self._optional("isLightForceEnabled")

    @property
    def light_device_settings(self) -> LightDeviceSettings | None:
        return self._optional("lightDeviceSettings", LightDeviceSettings.from_raw)

    @property
    def light_mode_settings(self) -> LightModeSettings | None:
        return self._optional("lightModeSettings", LightModeSettings.from_raw)

    @property
    def name(self) -> str | None:
        return self._optional("name")


class LinkStation(Model):
    """LinkStation object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        guid: str | None,
        id: str,
        is_alarm_hub: bool,
        last_event: float | None,
        led_settings: LinkStationLedSettings,
        mac: str,
        name: str | None,
        state: DeviceState | str,
        thread_state: LinkStationThreadState,
        type: str | None,
        alarm_hub: AlarmHubStatus | Unset = UNSET,
        model_key: str = "linkstation",
    ) -> None:
        super().__init__(
            {
                "alarmHub": alarm_hub,
                "guid": guid,
                "id": id,
                "isAlarmHub": is_alarm_hub,
                "lastEvent": last_event,
                "ledSettings": led_settings,
                "mac": mac,
                "modelKey": model_key,
                "name": name,
                "state": state,
                "threadState": thread_state,
                "type": type,
            }
        )

    @property
    def alarm_hub(self) -> AlarmHubStatus | None:
        return self._optional("alarmHub", AlarmHubStatus.from_raw)

    @property
    def guid(self) -> str | None:
        return self._required("guid")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def is_alarm_hub(self) -> bool:
        return self._required("isAlarmHub")

    @property
    def last_event(self) -> float | None:
        return self._required("lastEvent")

    @property
    def led_settings(self) -> LinkStationLedSettings:
        return self._required("ledSettings", LinkStationLedSettings.from_raw)

    @property
    def mac(self) -> str:
        return self._required("mac")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def name(self) -> str | None:
        return self._required("name")

    @property
    def state(self) -> DeviceState | str:
        return self._required("state", open_enum(DeviceState))

    @property
    def thread_state(self) -> LinkStationThreadState:
        return self._required("threadState", LinkStationThreadState.from_raw)

    @property
    def type(self) -> str | None:
        return self._required("type")


class LinkStationLedSettings(Model):
    """LinkStationLedSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_enabled: bool,
    ) -> None:
        super().__init__(
            {
                "isEnabled": is_enabled,
            }
        )

    @property
    def is_enabled(self) -> bool:
        return self._required("isEnabled")


class LinkStationThreadNetwork(Model):
    """LinkStationThreadNetwork object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        channel: int | None,
        error_reason: str | None,
        extended_pan_id: str | None,
        joined_device_count: int,
        last_updated_at: float,
        network_name: str | None,
        pan_id: str | None,
        role: LinkStationThreadNetworkRole | str | None,
        status: LinkStationThreadNetworkStatus | str,
    ) -> None:
        super().__init__(
            {
                "channel": channel,
                "errorReason": error_reason,
                "extendedPanId": extended_pan_id,
                "joinedDeviceCount": joined_device_count,
                "lastUpdatedAt": last_updated_at,
                "networkName": network_name,
                "panId": pan_id,
                "role": role,
                "status": status,
            }
        )

    @property
    def channel(self) -> int | None:
        return self._required("channel")

    @property
    def error_reason(self) -> str | None:
        return self._required("errorReason")

    @property
    def extended_pan_id(self) -> str | None:
        return self._required("extendedPanId")

    @property
    def joined_device_count(self) -> int:
        return self._required("joinedDeviceCount")

    @property
    def last_updated_at(self) -> float:
        return self._required("lastUpdatedAt")

    @property
    def network_name(self) -> str | None:
        return self._required("networkName")

    @property
    def pan_id(self) -> str | None:
        return self._required("panId")

    @property
    def role(self) -> LinkStationThreadNetworkRole | str | None:
        return self._required("role", open_enum(LinkStationThreadNetworkRole))

    @property
    def status(self) -> LinkStationThreadNetworkStatus | str:
        return self._required("status", open_enum(LinkStationThreadNetworkStatus))


class LinkStationThreadNetworkRole(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DISABLED = "disabled"
    DETACHED = "detached"
    CHILD = "child"
    ROUTER = "router"
    LEADER = "leader"


class LinkStationThreadNetworkStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    READY = "ready"
    ERROR = "error"


class LinkStationThreadState(Model):
    """LinkStationThreadState object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        network: LinkStationThreadNetwork | None,
    ) -> None:
        super().__init__(
            {
                "network": network,
            }
        )

    @property
    def network(self) -> LinkStationThreadNetwork | None:
        return self._required("network", LinkStationThreadNetwork.from_raw)


class LinkStationsPatchRequest(Model):
    """LinkStationsPatchRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "name": name,
            }
        )

    @property
    def name(self) -> str | None:
        return self._optional("name")


class Liveview(Model):
    """Liveview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        is_default: bool,
        is_global: bool,
        layout: float,
        name: str,
        owner: str,
        slots: list[LiveviewSlot],
        model_key: str = "liveview",
    ) -> None:
        super().__init__(
            {
                "id": id,
                "isDefault": is_default,
                "isGlobal": is_global,
                "layout": layout,
                "modelKey": model_key,
                "name": name,
                "owner": owner,
                "slots": slots,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def is_default(self) -> bool:
        return self._required("isDefault")

    @property
    def is_global(self) -> bool:
        return self._required("isGlobal")

    @property
    def layout(self) -> float:
        return self._required("layout")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def owner(self) -> str:
        return self._required("owner")

    @property
    def slots(self) -> list[LiveviewSlot]:
        return self._required("slots", list_of(LiveviewSlot.from_raw))


class LiveviewSlot(Model):
    """LiveviewSlot object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        cameras: list[str],
        cycle_interval: float,
        cycle_mode: LiveviewSlotCycleMode | str,
    ) -> None:
        super().__init__(
            {
                "cameras": cameras,
                "cycleInterval": cycle_interval,
                "cycleMode": cycle_mode,
            }
        )

    @property
    def cameras(self) -> list[str]:
        return self._required("cameras")

    @property
    def cycle_interval(self) -> float:
        return self._required("cycleInterval")

    @property
    def cycle_mode(self) -> LiveviewSlotCycleMode | str:
        return self._required("cycleMode", open_enum(LiveviewSlotCycleMode))


class LiveviewSlotCycleMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    MOTION = "motion"
    TIME = "time"


class ModelUpdateEvent(Model):
    """ModelUpdateEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        item: Any,
        type: str,
    ) -> None:
        super().__init__(
            {
                "item": item,
                "type": type,
            }
        )

    @property
    def item(self) -> Any:
        return self._required("item")

    @property
    def type(self) -> str:
        return self._required("type")


class MotionSettings(Model):
    """MotionSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_enabled: bool | Unset = UNSET,
        sensitivity: float | Unset = UNSET,
        sensitivity_when_armed: float | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "isEnabled": is_enabled,
                "sensitivity": sensitivity,
                "sensitivityWhenArmed": sensitivity_when_armed,
            }
        )

    @property
    def is_enabled(self) -> bool | None:
        return self._optional("isEnabled")

    @property
    def sensitivity(self) -> float | None:
        return self._optional("sensitivity")

    @property
    def sensitivity_when_armed(self) -> float | None:
        return self._optional("sensitivityWhenArmed")


class NfcCardScannedEvent(Model):
    """NfcCardScannedEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        metadata: NfcMetadata,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "nfcCardScanned",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> NfcMetadata:
        return self._required("metadata", NfcMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class NfcMetadata(Model):
    """NfcMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        nfc: NfcMetadataNfc,
    ) -> None:
        super().__init__(
            {
                "nfc": nfc,
            }
        )

    @property
    def nfc(self) -> NfcMetadataNfc:
        return self._required("nfc", NfcMetadataNfc.from_raw)


class NfcMetadataNfc(Model):
    """NfcMetadataNfc object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ulp_id: str | None,
    ) -> None:
        super().__init__(
            {
                "ulpId": ulp_id,
            }
        )

    @property
    def ulp_id(self) -> str | None:
        return self._required("ulpId")


class Nvr(Model):
    """Nvr object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        arm_mode: NvrArmMode,
        doorbell_settings: DoorbellSettings,
        feature_flags: NvrFeatureFlags,
        guid: str | None,
        id: str,
        mac: str,
        name: str | None,
        type: str,
        model_key: str = "nvr",
    ) -> None:
        super().__init__(
            {
                "armMode": arm_mode,
                "doorbellSettings": doorbell_settings,
                "featureFlags": feature_flags,
                "guid": guid,
                "id": id,
                "mac": mac,
                "modelKey": model_key,
                "name": name,
                "type": type,
            }
        )

    @property
    def arm_mode(self) -> NvrArmMode:
        return self._required("armMode", NvrArmMode.from_raw)

    @property
    def doorbell_settings(self) -> DoorbellSettings:
        return self._required("doorbellSettings", DoorbellSettings.from_raw)

    @property
    def feature_flags(self) -> NvrFeatureFlags:
        return self._required("featureFlags", NvrFeatureFlags.from_raw)

    @property
    def guid(self) -> str | None:
        return self._required("guid")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def mac(self) -> str:
        return self._required("mac")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def name(self) -> str | None:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


class NvrArmMode(Model):
    """NvrArmMode object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        arm_profile_id: str | None,
        armed_at: float | None,
        breach_detected_at: float | None,
        breach_event_count: float,
        breach_event_id: str | None,
        breach_trigger_event_id: str | None,
        status: NvrArmModeStatus | str,
        will_be_armed_at: float | None,
    ) -> None:
        super().__init__(
            {
                "armProfileId": arm_profile_id,
                "armedAt": armed_at,
                "breachDetectedAt": breach_detected_at,
                "breachEventCount": breach_event_count,
                "breachEventId": breach_event_id,
                "breachTriggerEventId": breach_trigger_event_id,
                "status": status,
                "willBeArmedAt": will_be_armed_at,
            }
        )

    @property
    def arm_profile_id(self) -> str | None:
        return self._required("armProfileId")

    @property
    def armed_at(self) -> float | None:
        return self._required("armedAt")

    @property
    def breach_detected_at(self) -> float | None:
        return self._required("breachDetectedAt")

    @property
    def breach_event_count(self) -> float:
        return self._required("breachEventCount")

    @property
    def breach_event_id(self) -> str | None:
        return self._required("breachEventId")

    @property
    def breach_trigger_event_id(self) -> str | None:
        return self._required("breachTriggerEventId")

    @property
    def status(self) -> NvrArmModeStatus | str:
        return self._required("status", open_enum(NvrArmModeStatus))

    @property
    def will_be_armed_at(self) -> float | None:
        return self._required("willBeArmedAt")


class NvrArmModeStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ARMING = "arming"
    ARMED = "armed"
    BREACH = "breach"
    DISABLED = "disabled"


class NvrFeatureFlags(Model):
    """NvrFeatureFlags object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        use_external_alarm_manager: bool,
    ) -> None:
        super().__init__(
            {
                "useExternalAlarmManager": use_external_alarm_manager,
            }
        )

    @property
    def use_external_alarm_manager(self) -> bool:
        return self._required("useExternalAlarmManager")


class ObjectType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    PERSON = "person"
    VEHICLE = "vehicle"
    PACKAGE = "package"
    LICENSE_PLATE = "licensePlate"
    FACE = "face"
    ANIMAL = "animal"


class OsdOverlayLocation(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    TOP_LEFT = "topLeft"
    TOP_MIDDLE = "topMiddle"
    TOP_RIGHT = "topRight"
    BOTTOM_LEFT = "bottomLeft"
    BOTTOM_MIDDLE = "bottomMiddle"
    BOTTOM_RIGHT = "bottomRight"


class OsdSettings(Model):
    """OsdSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_date_enabled: bool,
        is_debug_enabled: bool,
        is_logo_enabled: bool,
        is_name_enabled: bool,
        overlay_location: OsdOverlayLocation | str,
    ) -> None:
        super().__init__(
            {
                "isDateEnabled": is_date_enabled,
                "isDebugEnabled": is_debug_enabled,
                "isLogoEnabled": is_logo_enabled,
                "isNameEnabled": is_name_enabled,
                "overlayLocation": overlay_location,
            }
        )

    @property
    def is_date_enabled(self) -> bool:
        return self._required("isDateEnabled")

    @property
    def is_debug_enabled(self) -> bool:
        return self._required("isDebugEnabled")

    @property
    def is_logo_enabled(self) -> bool:
        return self._required("isLogoEnabled")

    @property
    def is_name_enabled(self) -> bool:
        return self._required("isNameEnabled")

    @property
    def overlay_location(self) -> OsdOverlayLocation | str:
        return self._required("overlayLocation", open_enum(OsdOverlayLocation))


class PosTransactionRequest(Model):
    """PosTransactionRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        amount: float,
        external_id: str,
        type: PosTransactionRequestType | str,
        currency: str | Unset = UNSET,
        line_items: list[PosTransactionRequestLineItem] | Unset = UNSET,
        location: PosTransactionRequestLocation | Unset = UNSET,
        payment_types: list[str] | Unset = UNSET,
        timestamp: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "amount": amount,
                "currency": currency,
                "externalId": external_id,
                "lineItems": line_items,
                "location": location,
                "paymentTypes": payment_types,
                "timestamp": timestamp,
                "type": type,
            }
        )

    @property
    def amount(self) -> float:
        return self._required("amount")

    @property
    def currency(self) -> str | None:
        return self._optional("currency")

    @property
    def external_id(self) -> str:
        return self._required("externalId")

    @property
    def line_items(self) -> list[PosTransactionRequestLineItem] | None:
        return self._optional("lineItems", list_of(PosTransactionRequestLineItem.from_raw))

    @property
    def location(self) -> PosTransactionRequestLocation | None:
        return self._optional("location", PosTransactionRequestLocation.from_raw)

    @property
    def payment_types(self) -> list[str] | None:
        return self._optional("paymentTypes")

    @property
    def timestamp(self) -> int | None:
        return self._optional("timestamp")

    @property
    def type(self) -> PosTransactionRequestType | str:
        return self._required("type", open_enum(PosTransactionRequestType))


class PosTransactionRequestLineItem(Model):
    """PosTransactionRequestLineItem object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        quantity: int,
        title: str,
    ) -> None:
        super().__init__(
            {
                "quantity": quantity,
                "title": title,
            }
        )

    @property
    def quantity(self) -> int:
        return self._required("quantity")

    @property
    def title(self) -> str:
        return self._required("title")


class PosTransactionRequestLocation(Model):
    """PosTransactionRequestLocation object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        name: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "id": id,
                "name": name,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def name(self) -> str | None:
        return self._optional("name")


class PosTransactionRequestType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SALE = "sale"
    REFUND = "refund"


class PosTransactionResponse(Model):
    """PosTransactionResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        created: bool,
        event_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "created": created,
                "eventId": event_id,
            }
        )

    @property
    def created(self) -> bool:
        return self._required("created")

    @property
    def event_id(self) -> str | None:
        return self._optional("eventId")


class Relay(Model):
    """Relay object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        guid: str | None,
        id: str,
        inputs: list[RelayInput],
        led_settings: RelayLedSettings,
        mac: str,
        name: str | None,
        outputs: list[RelayOutput],
        state: DeviceState | str,
        type: str | None,
        wireless_connection_state: WirelessConnectionState,
        model_key: str = "relay",
    ) -> None:
        super().__init__(
            {
                "guid": guid,
                "id": id,
                "inputs": inputs,
                "ledSettings": led_settings,
                "mac": mac,
                "modelKey": model_key,
                "name": name,
                "outputs": outputs,
                "state": state,
                "type": type,
                "wirelessConnectionState": wireless_connection_state,
            }
        )

    @property
    def guid(self) -> str | None:
        return self._required("guid")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def inputs(self) -> list[RelayInput]:
        return self._required("inputs", list_of(RelayInput.from_raw))

    @property
    def led_settings(self) -> RelayLedSettings:
        return self._required("ledSettings", RelayLedSettings.from_raw)

    @property
    def mac(self) -> str:
        return self._required("mac")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def name(self) -> str | None:
        return self._required("name")

    @property
    def outputs(self) -> list[RelayOutput]:
        return self._required("outputs", list_of(RelayOutput.from_raw))

    @property
    def state(self) -> DeviceState | str:
        return self._required("state", open_enum(DeviceState))

    @property
    def type(self) -> str | None:
        return self._required("type")

    @property
    def wireless_connection_state(self) -> WirelessConnectionState:
        return self._required("wirelessConnectionState", WirelessConnectionState.from_raw)


class RelayInput(Model):
    """RelayInput object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action_output_id: float | None,
        action_trigger: RelayInputActionTrigger | str | None,
        action_type: RelayInputActionType | str | None,
        id: float,
        name: str | None,
        state: RelayInputState | str | None,
    ) -> None:
        super().__init__(
            {
                "actionOutputId": action_output_id,
                "actionTrigger": action_trigger,
                "actionType": action_type,
                "id": id,
                "name": name,
                "state": state,
            }
        )

    @property
    def action_output_id(self) -> float | None:
        return self._required("actionOutputId")

    @property
    def action_trigger(self) -> RelayInputActionTrigger | str | None:
        return self._required("actionTrigger", open_enum(RelayInputActionTrigger))

    @property
    def action_type(self) -> RelayInputActionType | str | None:
        return self._required("actionType", open_enum(RelayInputActionType))

    @property
    def id(self) -> float:
        return self._required("id")

    @property
    def name(self) -> str | None:
        return self._required("name")

    @property
    def state(self) -> RelayInputState | str | None:
        return self._required("state", open_enum(RelayInputState))


class RelayInputActionTrigger(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SWITCHED_ON = "switchedOn"
    SWITCHED_OFF = "switchedOff"


class RelayInputActionType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SET_OUTPUT_ON = "setOutputOn"
    SET_OUTPUT_OFF = "setOutputOff"
    TOGGLE_OUTPUT = "toggleOutput"
    FOLLOW_INPUT = "followInput"


class RelayInputChangedEvent(Model):
    """RelayInputChangedEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        metadata: RelayInputChangedEventMetadata,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "relayInputChanged",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> RelayInputChangedEventMetadata:
        return self._required("metadata", RelayInputChangedEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class RelayInputChangedEventMetadata(Model):
    """RelayInputChangedEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        input_channel: RelayInputChangedEventMetadataInputChannel,
        input_state: RelayInputChangedEventMetadataInputState,
    ) -> None:
        super().__init__(
            {
                "inputChannel": input_channel,
                "inputState": input_state,
            }
        )

    @property
    def input_channel(self) -> RelayInputChangedEventMetadataInputChannel:
        return self._required("inputChannel", RelayInputChangedEventMetadataInputChannel.from_raw)

    @property
    def input_state(self) -> RelayInputChangedEventMetadataInputState:
        return self._required("inputState", RelayInputChangedEventMetadataInputState.from_raw)


class RelayInputChangedEventMetadataInputChannel(Model):
    """RelayInputChangedEventMetadataInputChannel object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> str:
        return self._required("text")


class RelayInputChangedEventMetadataInputState(Model):
    """RelayInputChangedEventMetadataInputState object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: RelayInputChangedEventMetadataInputStateText | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> RelayInputChangedEventMetadataInputStateText | str:
        return self._required("text", open_enum(RelayInputChangedEventMetadataInputStateText))


class RelayInputChangedEventMetadataInputStateText(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CIRCUIT_CLOSED = "circuitClosed"
    CIRCUIT_OPEN = "circuitOpen"


class RelayInputState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ON = "on"
    OFF = "off"


class RelayLedSettings(Model):
    """RelayLedSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_enabled: bool,
    ) -> None:
        super().__init__(
            {
                "isEnabled": is_enabled,
            }
        )

    @property
    def is_enabled(self) -> bool:
        return self._required("isEnabled")


class RelayOutput(Model):
    """RelayOutput object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        delay: float | None,
        id: float,
        name: str | None,
        pulse_duration: float | None,
        reboot_state: RelayOutputRebootState | str,
        state: RelayOutputState | str | None,
        type: RelayOutputType | str | None,
    ) -> None:
        super().__init__(
            {
                "delay": delay,
                "id": id,
                "name": name,
                "pulseDuration": pulse_duration,
                "rebootState": reboot_state,
                "state": state,
                "type": type,
            }
        )

    @property
    def delay(self) -> float | None:
        return self._required("delay")

    @property
    def id(self) -> float:
        return self._required("id")

    @property
    def name(self) -> str | None:
        return self._required("name")

    @property
    def pulse_duration(self) -> float | None:
        return self._required("pulseDuration")

    @property
    def reboot_state(self) -> RelayOutputRebootState | str:
        return self._required("rebootState", open_enum(RelayOutputRebootState))

    @property
    def state(self) -> RelayOutputState | str | None:
        return self._required("state", open_enum(RelayOutputState))

    @property
    def type(self) -> RelayOutputType | str | None:
        return self._required("type", open_enum(RelayOutputType))


class RelayOutputRebootState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    RESTORE = "restore"
    ON = "on"
    OFF = "off"


class RelayOutputState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ON = "on"
    OFF = "off"
    OFF_OTP = "offOtp"


class RelayOutputType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    GARAGE_DOOR = "garageDoor"
    GATE = "gate"
    VALVE = "valve"
    SIREN = "siren"
    CUSTOM = "custom"


class RelaysActivateOutputRequest(Model):
    """RelaysActivateOutputRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        pulse_duration: int | Unset = UNSET,
        state: RelaysActivateOutputRequestState | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "pulseDuration": pulse_duration,
                "state": state,
            }
        )

    @property
    def pulse_duration(self) -> int | None:
        return self._optional("pulseDuration")

    @property
    def state(self) -> RelaysActivateOutputRequestState | str | None:
        return self._optional("state", open_enum(RelaysActivateOutputRequestState))


class RelaysActivateOutputRequestState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ON = "on"
    OFF = "off"


class RelaysPatchRequest(Model):
    """RelaysPatchRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        led_settings: RelaysPatchRequestLedSettings | Unset = UNSET,
        name: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "ledSettings": led_settings,
                "name": name,
            }
        )

    @property
    def led_settings(self) -> RelaysPatchRequestLedSettings | None:
        return self._optional("ledSettings", RelaysPatchRequestLedSettings.from_raw)

    @property
    def name(self) -> str | None:
        return self._optional("name")


class RelaysPatchRequestLedSettings(Model):
    """RelaysPatchRequestLedSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_enabled: bool | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "isEnabled": is_enabled,
            }
        )

    @property
    def is_enabled(self) -> bool | None:
        return self._optional("isEnabled")


class RingEvent(Model):
    """RingEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "ring",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class RingSettings(Model):
    """RingSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        camera_id: str,
        repeat_times: float,
        ringtone_id: str,
        volume: float,
    ) -> None:
        super().__init__(
            {
                "cameraId": camera_id,
                "repeatTimes": repeat_times,
                "ringtoneId": ringtone_id,
                "volume": volume,
            }
        )

    @property
    def camera_id(self) -> str:
        return self._required("cameraId")

    @property
    def repeat_times(self) -> float:
        return self._required("repeatTimes")

    @property
    def ringtone_id(self) -> str:
        return self._required("ringtoneId")

    @property
    def volume(self) -> float:
        return self._required("volume")


class Sensor(Model):
    """Sensor object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        alarm_settings: AlarmSettings,
        alarm_triggered_at: float | None,
        arm_profile_ids: list[str] | None,
        battery_status: BatteryStatus,
        external_leak_detected_at: float | None,
        glass_break_settings: GlassBreakSettings,
        guid: str | None,
        has_custom_sensitivity_when_armed: bool,
        humidity_settings: HumiditySettings,
        id: str,
        is_motion_detected: bool,
        is_mounted_incorrectly: bool | None,
        is_opened: bool | None,
        leak_detected_at: float | None,
        leak_settings: LeakSettings,
        light_settings: LightSettings,
        mac: str,
        motion_detected_at: float | None,
        motion_settings: MotionSettings,
        mount_type: SensorMountType | str,
        name: str | None,
        open_status_changed_at: float | None,
        schedule_mode: SensorScheduleMode | str,
        state: DeviceState | str,
        stats: SensorStats,
        tampering_detected_at: float | None,
        temperature_settings: TemperatureSettings,
        type: str | None,
        wireless_connection_state: WirelessConnectionState,
        feature_flags: SensorFeatureFlags | Unset = UNSET,
        model_key: str = "sensor",
    ) -> None:
        super().__init__(
            {
                "alarmSettings": alarm_settings,
                "alarmTriggeredAt": alarm_triggered_at,
                "armProfileIds": arm_profile_ids,
                "batteryStatus": battery_status,
                "externalLeakDetectedAt": external_leak_detected_at,
                "featureFlags": feature_flags,
                "glassBreakSettings": glass_break_settings,
                "guid": guid,
                "hasCustomSensitivityWhenArmed": has_custom_sensitivity_when_armed,
                "humiditySettings": humidity_settings,
                "id": id,
                "isMotionDetected": is_motion_detected,
                "isMountedIncorrectly": is_mounted_incorrectly,
                "isOpened": is_opened,
                "leakDetectedAt": leak_detected_at,
                "leakSettings": leak_settings,
                "lightSettings": light_settings,
                "mac": mac,
                "modelKey": model_key,
                "motionDetectedAt": motion_detected_at,
                "motionSettings": motion_settings,
                "mountType": mount_type,
                "name": name,
                "openStatusChangedAt": open_status_changed_at,
                "scheduleMode": schedule_mode,
                "state": state,
                "stats": stats,
                "tamperingDetectedAt": tampering_detected_at,
                "temperatureSettings": temperature_settings,
                "type": type,
                "wirelessConnectionState": wireless_connection_state,
            }
        )

    @property
    def alarm_settings(self) -> AlarmSettings:
        return self._required("alarmSettings", AlarmSettings.from_raw)

    @property
    def alarm_triggered_at(self) -> float | None:
        return self._required("alarmTriggeredAt")

    @property
    def arm_profile_ids(self) -> list[str] | None:
        return self._required("armProfileIds")

    @property
    def battery_status(self) -> BatteryStatus:
        return self._required("batteryStatus", BatteryStatus.from_raw)

    @property
    def external_leak_detected_at(self) -> float | None:
        return self._required("externalLeakDetectedAt")

    @property
    def feature_flags(self) -> SensorFeatureFlags | None:
        return self._optional("featureFlags", SensorFeatureFlags.from_raw)

    @property
    def glass_break_settings(self) -> GlassBreakSettings:
        return self._required("glassBreakSettings", GlassBreakSettings.from_raw)

    @property
    def guid(self) -> str | None:
        return self._required("guid")

    @property
    def has_custom_sensitivity_when_armed(self) -> bool:
        return self._required("hasCustomSensitivityWhenArmed")

    @property
    def humidity_settings(self) -> HumiditySettings:
        return self._required("humiditySettings", HumiditySettings.from_raw)

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def is_motion_detected(self) -> bool:
        return self._required("isMotionDetected")

    @property
    def is_mounted_incorrectly(self) -> bool | None:
        return self._required("isMountedIncorrectly")

    @property
    def is_opened(self) -> bool | None:
        return self._required("isOpened")

    @property
    def leak_detected_at(self) -> float | None:
        return self._required("leakDetectedAt")

    @property
    def leak_settings(self) -> LeakSettings:
        return self._required("leakSettings", LeakSettings.from_raw)

    @property
    def light_settings(self) -> LightSettings:
        return self._required("lightSettings", LightSettings.from_raw)

    @property
    def mac(self) -> str:
        return self._required("mac")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def motion_detected_at(self) -> float | None:
        return self._required("motionDetectedAt")

    @property
    def motion_settings(self) -> MotionSettings:
        return self._required("motionSettings", MotionSettings.from_raw)

    @property
    def mount_type(self) -> SensorMountType | str:
        return self._required("mountType", open_enum(SensorMountType))

    @property
    def name(self) -> str | None:
        return self._required("name")

    @property
    def open_status_changed_at(self) -> float | None:
        return self._required("openStatusChangedAt")

    @property
    def schedule_mode(self) -> SensorScheduleMode | str:
        return self._required("scheduleMode", open_enum(SensorScheduleMode))

    @property
    def state(self) -> DeviceState | str:
        return self._required("state", open_enum(DeviceState))

    @property
    def stats(self) -> SensorStats:
        return self._required("stats", SensorStats.from_raw)

    @property
    def tampering_detected_at(self) -> float | None:
        return self._required("tamperingDetectedAt")

    @property
    def temperature_settings(self) -> TemperatureSettings:
        return self._required("temperatureSettings", TemperatureSettings.from_raw)

    @property
    def type(self) -> str | None:
        return self._required("type")

    @property
    def wireless_connection_state(self) -> WirelessConnectionState:
        return self._required("wirelessConnectionState", WirelessConnectionState.from_raw)


class SensorAlarmEvent(Model):
    """SensorAlarmEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        metadata: SensorAlarmEventMetadata,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorAlarm",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> SensorAlarmEventMetadata:
        return self._required("metadata", SensorAlarmEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorAlarmEventMetadata(Model):
    """SensorAlarmEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        alarm_type: SensorAlarmEventMetadataAlarmType,
    ) -> None:
        super().__init__(
            {
                "alarmType": alarm_type,
            }
        )

    @property
    def alarm_type(self) -> SensorAlarmEventMetadataAlarmType:
        return self._required("alarmType", SensorAlarmEventMetadataAlarmType.from_raw)


class SensorAlarmEventMetadataAlarmType(Model):
    """SensorAlarmEventMetadataAlarmType object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: SensorAlarmEventMetadataAlarmTypeText | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> SensorAlarmEventMetadataAlarmTypeText | str:
        return self._required("text", open_enum(SensorAlarmEventMetadataAlarmTypeText))


class SensorAlarmEventMetadataAlarmTypeText(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SMOKE = "smoke"
    CO = "CO"
    GLASS_BREAK = "glassBreak"
    SENSOR_BUTTON_PRESS = "sensorButtonPress"
    TAMPER = "tamper"
    SHORT = "short"
    CUT = "cut"


class SensorBatteryLowEvent(Model):
    """SensorBatteryLowEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        metadata: SensorBatteryLowEventMetadata,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorBatteryLow",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> SensorBatteryLowEventMetadata:
        return self._required("metadata", SensorBatteryLowEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorBatteryLowEventMetadata(Model):
    """SensorBatteryLowEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        sensor_battery_percentage: SensorBatteryLowEventMetadataSensorBatteryPercentage,
    ) -> None:
        super().__init__(
            {
                "sensorBatteryPercentage": sensor_battery_percentage,
            }
        )

    @property
    def sensor_battery_percentage(self) -> SensorBatteryLowEventMetadataSensorBatteryPercentage:
        return self._required("sensorBatteryPercentage", SensorBatteryLowEventMetadataSensorBatteryPercentage.from_raw)


class SensorBatteryLowEventMetadataSensorBatteryPercentage(Model):
    """SensorBatteryLowEventMetadataSensorBatteryPercentage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        number: float,
    ) -> None:
        super().__init__(
            {
                "number": number,
            }
        )

    @property
    def number(self) -> float:
        return self._required("number")


class SensorButtonPressedEvent(Model):
    """SensorButtonPressedEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        metadata: SensorButtonPressedEventMetadata,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorButtonPressed",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> SensorButtonPressedEventMetadata:
        return self._required("metadata", SensorButtonPressedEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorButtonPressedEventMetadata(Model):
    """SensorButtonPressedEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        button: SensorButtonPressedEventMetadataButton,
    ) -> None:
        super().__init__(
            {
                "button": button,
            }
        )

    @property
    def button(self) -> SensorButtonPressedEventMetadataButton:
        return self._required("button", SensorButtonPressedEventMetadataButton.from_raw)


class SensorButtonPressedEventMetadataButton(Model):
    """SensorButtonPressedEventMetadataButton object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: SensorButtonPressedEventMetadataButtonText | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> SensorButtonPressedEventMetadataButtonText | str:
        return self._required("text", open_enum(SensorButtonPressedEventMetadataButtonText))


class SensorButtonPressedEventMetadataButtonText(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    FUNCTION = "function"
    ALARM_HUB_BUTTON = "alarmHubButton"
    ARM = "arm"
    DISARM = "disarm"
    NIGHT = "night"
    PANIC = "panic"
    LEFT = "left"
    RIGHT = "right"
    INPUT1 = "input1"
    INPUT2 = "input2"
    MAIN = "main"


class SensorClosedEvent(Model):
    """SensorClosedEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        metadata: SensorClosedEventMetadata,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorClosed",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> SensorClosedEventMetadata:
        return self._required("metadata", SensorClosedEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorClosedEventMetadata(Model):
    """SensorClosedEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        sensor_mount_type: SensorClosedEventMetadataSensorMountType,
    ) -> None:
        super().__init__(
            {
                "sensorMountType": sensor_mount_type,
            }
        )

    @property
    def sensor_mount_type(self) -> SensorClosedEventMetadataSensorMountType:
        return self._required("sensorMountType", SensorClosedEventMetadataSensorMountType.from_raw)


class SensorClosedEventMetadataSensorMountType(Model):
    """SensorClosedEventMetadataSensorMountType object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: SensorMountType | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> SensorMountType | str:
        return self._required("text", open_enum(SensorMountType))


class SensorCoFaultEvent(Model):
    """SensorCoFaultEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorCoFault",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorExtremeValueEvent(Model):
    """SensorExtremeValueEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        metadata: SensorExtremeValueEventMetadata,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorExtremeValues",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> SensorExtremeValueEventMetadata:
        return self._required("metadata", SensorExtremeValueEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorExtremeValueEventMetadata(Model):
    """SensorExtremeValueEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        sensor_type: SensorExtremeValueEventMetadataSensorType,
        sensor_value: SensorExtremeValueEventMetadataSensorValue,
        status: SensorExtremeValueEventMetadataStatus,
    ) -> None:
        super().__init__(
            {
                "sensorType": sensor_type,
                "sensorValue": sensor_value,
                "status": status,
            }
        )

    @property
    def sensor_type(self) -> SensorExtremeValueEventMetadataSensorType:
        return self._required("sensorType", SensorExtremeValueEventMetadataSensorType.from_raw)

    @property
    def sensor_value(self) -> SensorExtremeValueEventMetadataSensorValue:
        return self._required("sensorValue", SensorExtremeValueEventMetadataSensorValue.from_raw)

    @property
    def status(self) -> SensorExtremeValueEventMetadataStatus:
        return self._required("status", SensorExtremeValueEventMetadataStatus.from_raw)


class SensorExtremeValueEventMetadataSensorType(Model):
    """SensorExtremeValueEventMetadataSensorType object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: SensorExtremeValueEventMetadataSensorTypeText | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> SensorExtremeValueEventMetadataSensorTypeText | str:
        return self._required("text", open_enum(SensorExtremeValueEventMetadataSensorTypeText))


class SensorExtremeValueEventMetadataSensorTypeText(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    TEMPERATURE = "temperature"
    LIGHT = "light"
    HUMIDITY = "humidity"
    AQI = "aqi"
    VAPE = "vape"
    TVOC = "tvoc"
    PM1_P0 = "pm1p0"
    PM2_P5 = "pm2p5"
    PM4_P0 = "pm4p0"
    PM10_P0 = "pm10p0"
    NOX = "nox"
    CO2 = "co2"
    VOC = "voc"


class SensorExtremeValueEventMetadataSensorValue(Model):
    """SensorExtremeValueEventMetadataSensorValue object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: float,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> float:
        return self._required("text")


class SensorExtremeValueEventMetadataStatus(Model):
    """SensorExtremeValueEventMetadataStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: SensorStatus | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> SensorStatus | str:
        return self._required("text", open_enum(SensorStatus))


class SensorFeatureFlags(Model):
    """SensorFeatureFlags object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        humidity: SensorIntegrationFeatureCapability | Unset = UNSET,
        light: SensorIntegrationFeatureCapability | Unset = UNSET,
        motion: SensorIntegrationFeatureCapability | Unset = UNSET,
        open: SensorIntegrationFeatureCapability | Unset = UNSET,
        smoke: SensorIntegrationFeatureCapability | Unset = UNSET,
        tamper: SensorIntegrationFeatureCapability | Unset = UNSET,
        temperature: SensorIntegrationFeatureCapability | Unset = UNSET,
        water_leak: SensorIntegrationFeatureCapability | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "humidity": humidity,
                "light": light,
                "motion": motion,
                "open": open,
                "smoke": smoke,
                "tamper": tamper,
                "temperature": temperature,
                "waterLeak": water_leak,
            }
        )

    @property
    def humidity(self) -> SensorIntegrationFeatureCapability | None:
        return self._optional("humidity", SensorIntegrationFeatureCapability.from_raw)

    @property
    def light(self) -> SensorIntegrationFeatureCapability | None:
        return self._optional("light", SensorIntegrationFeatureCapability.from_raw)

    @property
    def motion(self) -> SensorIntegrationFeatureCapability | None:
        return self._optional("motion", SensorIntegrationFeatureCapability.from_raw)

    @property
    def open(self) -> SensorIntegrationFeatureCapability | None:
        return self._optional("open", SensorIntegrationFeatureCapability.from_raw)

    @property
    def smoke(self) -> SensorIntegrationFeatureCapability | None:
        return self._optional("smoke", SensorIntegrationFeatureCapability.from_raw)

    @property
    def tamper(self) -> SensorIntegrationFeatureCapability | None:
        return self._optional("tamper", SensorIntegrationFeatureCapability.from_raw)

    @property
    def temperature(self) -> SensorIntegrationFeatureCapability | None:
        return self._optional("temperature", SensorIntegrationFeatureCapability.from_raw)

    @property
    def water_leak(self) -> SensorIntegrationFeatureCapability | None:
        return self._optional("waterLeak", SensorIntegrationFeatureCapability.from_raw)


class SensorIntegrationFeatureCapability(Model):
    """SensorIntegrationFeatureCapability object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        channel_count: int,
    ) -> None:
        super().__init__(
            {
                "channelCount": channel_count,
            }
        )

    @property
    def channel_count(self) -> int:
        return self._required("channelCount")


class SensorMotionEvent(Model):
    """SensorMotionEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorMotion",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorMountType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DOOR = "door"
    WINDOW = "window"
    GARAGE = "garage"
    LEAK = "leak"
    NONE = "none"


class SensorOpenEvent(Model):
    """SensorOpenEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        metadata: SensorOpenEventMetadata,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorOpened",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> SensorOpenEventMetadata:
        return self._required("metadata", SensorOpenEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorOpenEventMetadata(Model):
    """SensorOpenEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        sensor_mount_type: SensorOpenEventMetadataSensorMountType,
    ) -> None:
        super().__init__(
            {
                "sensorMountType": sensor_mount_type,
            }
        )

    @property
    def sensor_mount_type(self) -> SensorOpenEventMetadataSensorMountType:
        return self._required("sensorMountType", SensorOpenEventMetadataSensorMountType.from_raw)


class SensorOpenEventMetadataSensorMountType(Model):
    """SensorOpenEventMetadataSensorMountType object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: SensorMountType | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> SensorMountType | str:
        return self._required("text", open_enum(SensorMountType))


class SensorScheduleMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ALWAYS = "always"
    WHEN_ARMED = "when_armed"


class SensorSmokeBatteryLowEvent(Model):
    """SensorSmokeBatteryLowEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorSmokeBatteryLow",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorSmokeEndOfLifeEvent(Model):
    """SensorSmokeEndOfLifeEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorSmokeEndOfLife",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorSmokeFaultEvent(Model):
    """SensorSmokeFaultEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorSmokeFault",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorSmokeNeedsCleaningEvent(Model):
    """SensorSmokeNeedsCleaningEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorSmokeNeedsCleaning",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorSmokeTestEvent(Model):
    """SensorSmokeTestEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        metadata: SensorSmokeTestEventMetadata,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorSmokeTest",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> SensorSmokeTestEventMetadata:
        return self._required("metadata", SensorSmokeTestEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorSmokeTestEventMetadata(Model):
    """SensorSmokeTestEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        source: SensorSmokeTestEventMetadataSource | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "source": source,
            }
        )

    @property
    def source(self) -> SensorSmokeTestEventMetadataSource | str | None:
        return self._optional("source", open_enum(SensorSmokeTestEventMetadataSource))


class SensorSmokeTestEventMetadataSource(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    REMOTE = "remote"
    LOCAL = "local"


class SensorStats(Model):
    """SensorStats object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        humidity: SensorStatsHumidity | Unset = UNSET,
        light: SensorStatsLight | Unset = UNSET,
        temperature: SensorStatsTemperature | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "humidity": humidity,
                "light": light,
                "temperature": temperature,
            }
        )

    @property
    def humidity(self) -> SensorStatsHumidity | None:
        return self._optional("humidity", SensorStatsHumidity.from_raw)

    @property
    def light(self) -> SensorStatsLight | None:
        return self._optional("light", SensorStatsLight.from_raw)

    @property
    def temperature(self) -> SensorStatsTemperature | None:
        return self._optional("temperature", SensorStatsTemperature.from_raw)


class SensorStatsHumidity(Model):
    """SensorStatsHumidity object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        status: SensorStatus | str | Unset = UNSET,
        value: float | None | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "status": status,
                "value": value,
            }
        )

    @property
    def status(self) -> SensorStatus | str | None:
        return self._optional("status", open_enum(SensorStatus))

    @property
    def value(self) -> float | None:
        return self._optional("value")


class SensorStatsLight(Model):
    """SensorStatsLight object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        status: SensorStatus | str | Unset = UNSET,
        value: float | None | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "status": status,
                "value": value,
            }
        )

    @property
    def status(self) -> SensorStatus | str | None:
        return self._optional("status", open_enum(SensorStatus))

    @property
    def value(self) -> float | None:
        return self._optional("value")


class SensorStatsTemperature(Model):
    """SensorStatsTemperature object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        status: SensorStatus | str | Unset = UNSET,
        value: float | None | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "status": status,
                "value": value,
            }
        )

    @property
    def status(self) -> SensorStatus | str | None:
        return self._optional("status", open_enum(SensorStatus))

    @property
    def value(self) -> float | None:
        return self._optional("value")


class SensorStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NEUTRAL = "neutral"
    LOW = "low"
    SAFE = "safe"
    HIGH = "high"
    UNKNOWN = "unknown"


class SensorTamperEvent(Model):
    """SensorTamperEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorTamper",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorVapeEvent(Model):
    """SensorVapeEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorVape",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorWaterLeakEvent(Model):
    """SensorWaterLeakEvent object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device: str,
        id: str,
        metadata: SensorWaterLeakEventMetadata,
        start: float,
        end: float | None | Unset = UNSET,
        model_key: str = "event",
        type: str = "sensorWaterLeak",
    ) -> None:
        super().__init__(
            {
                "device": device,
                "end": end,
                "id": id,
                "metadata": metadata,
                "modelKey": model_key,
                "start": start,
                "type": type,
            }
        )

    @property
    def device(self) -> str:
        return self._required("device")

    @property
    def end(self) -> float | None:
        return self._optional("end")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> SensorWaterLeakEventMetadata:
        return self._required("metadata", SensorWaterLeakEventMetadata.from_raw)

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def start(self) -> float:
        return self._required("start")

    @property
    def type(self) -> str:
        return self._required("type")


class SensorWaterLeakEventMetadata(Model):
    """SensorWaterLeakEventMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        sensor_mount_type: SensorWaterLeakEventMetadataSensorMountType,
    ) -> None:
        super().__init__(
            {
                "sensorMountType": sensor_mount_type,
            }
        )

    @property
    def sensor_mount_type(self) -> SensorWaterLeakEventMetadataSensorMountType:
        return self._required("sensorMountType", SensorWaterLeakEventMetadataSensorMountType.from_raw)


class SensorWaterLeakEventMetadataSensorMountType(Model):
    """SensorWaterLeakEventMetadataSensorMountType object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        text: SensorMountType | str,
    ) -> None:
        super().__init__(
            {
                "text": text,
            }
        )

    @property
    def text(self) -> SensorMountType | str:
        return self._required("text", open_enum(SensorMountType))


class SensorsPatchRequest(Model):
    """SensorsPatchRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        alarm_settings: AlarmSettings | Unset = UNSET,
        arm_profile_ids: list[str] | None | Unset = UNSET,
        glass_break_settings: GlassBreakSettings | Unset = UNSET,
        has_custom_sensitivity_when_armed: bool | Unset = UNSET,
        humidity_settings: HumiditySettings | Unset = UNSET,
        light_settings: LightSettings | Unset = UNSET,
        motion_settings: MotionSettings | Unset = UNSET,
        name: str | Unset = UNSET,
        schedule_mode: SensorsPatchRequestScheduleMode | str | Unset = UNSET,
        temperature_settings: TemperatureSettings | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "alarmSettings": alarm_settings,
                "armProfileIds": arm_profile_ids,
                "glassBreakSettings": glass_break_settings,
                "hasCustomSensitivityWhenArmed": has_custom_sensitivity_when_armed,
                "humiditySettings": humidity_settings,
                "lightSettings": light_settings,
                "motionSettings": motion_settings,
                "name": name,
                "scheduleMode": schedule_mode,
                "temperatureSettings": temperature_settings,
            }
        )

    @property
    def alarm_settings(self) -> AlarmSettings | None:
        return self._optional("alarmSettings", AlarmSettings.from_raw)

    @property
    def arm_profile_ids(self) -> list[str] | None:
        return self._optional("armProfileIds")

    @property
    def glass_break_settings(self) -> GlassBreakSettings | None:
        return self._optional("glassBreakSettings", GlassBreakSettings.from_raw)

    @property
    def has_custom_sensitivity_when_armed(self) -> bool | None:
        return self._optional("hasCustomSensitivityWhenArmed")

    @property
    def humidity_settings(self) -> HumiditySettings | None:
        return self._optional("humiditySettings", HumiditySettings.from_raw)

    @property
    def light_settings(self) -> LightSettings | None:
        return self._optional("lightSettings", LightSettings.from_raw)

    @property
    def motion_settings(self) -> MotionSettings | None:
        return self._optional("motionSettings", MotionSettings.from_raw)

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def schedule_mode(self) -> SensorsPatchRequestScheduleMode | str | None:
        return self._optional("scheduleMode", open_enum(SensorsPatchRequestScheduleMode))

    @property
    def temperature_settings(self) -> TemperatureSettings | None:
        return self._optional("temperatureSettings", TemperatureSettings.from_raw)


class SensorsPatchRequestScheduleMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ALWAYS = "always"
    WHEN_ARMED = "when_armed"


class SignalState(Model):
    """SignalState object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        signal_quality: float | None,
        signal_strength: float | None,
    ) -> None:
        super().__init__(
            {
                "signalQuality": signal_quality,
                "signalStrength": signal_strength,
            }
        )

    @property
    def signal_quality(self) -> float | None:
        return self._required("signalQuality")

    @property
    def signal_strength(self) -> float | None:
        return self._required("signalStrength")


class Siren(Model):
    """Siren object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        connection_type: SirenConnectionType | str,
        guid: str | None,
        id: str,
        led_settings: SirenLedSettingsExternal,
        mac: str,
        name: str | None,
        siren_status: SirenStatus,
        state: DeviceState | str,
        type: str | None,
        volume: int,
        wireless_connection_state: WirelessConnectionState,
        model_key: str = "siren",
    ) -> None:
        super().__init__(
            {
                "connectionType": connection_type,
                "guid": guid,
                "id": id,
                "ledSettings": led_settings,
                "mac": mac,
                "modelKey": model_key,
                "name": name,
                "sirenStatus": siren_status,
                "state": state,
                "type": type,
                "volume": volume,
                "wirelessConnectionState": wireless_connection_state,
            }
        )

    @property
    def connection_type(self) -> SirenConnectionType | str:
        return self._required("connectionType", open_enum(SirenConnectionType))

    @property
    def guid(self) -> str | None:
        return self._required("guid")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def led_settings(self) -> SirenLedSettingsExternal:
        return self._required("ledSettings", SirenLedSettingsExternal.from_raw)

    @property
    def mac(self) -> str:
        return self._required("mac")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def name(self) -> str | None:
        return self._required("name")

    @property
    def siren_status(self) -> SirenStatus:
        return self._required("sirenStatus", SirenStatus.from_raw)

    @property
    def state(self) -> DeviceState | str:
        return self._required("state", open_enum(DeviceState))

    @property
    def type(self) -> str | None:
        return self._required("type")

    @property
    def volume(self) -> int:
        return self._required("volume")

    @property
    def wireless_connection_state(self) -> WirelessConnectionState:
        return self._required("wirelessConnectionState", WirelessConnectionState.from_raw)


class SirenConnectionType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    UCP4 = "ucp4"
    LORA = "lora"


class SirenLedSettingsExternal(Model):
    """SirenLedSettingsExternal object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_enabled: bool,
    ) -> None:
        super().__init__(
            {
                "isEnabled": is_enabled,
            }
        )

    @property
    def is_enabled(self) -> bool:
        return self._required("isEnabled")


class SirenStatus(Model):
    """SirenStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        activated_at: float | None,
        duration: float | None,
        is_active: bool,
    ) -> None:
        super().__init__(
            {
                "activatedAt": activated_at,
                "duration": duration,
                "isActive": is_active,
            }
        )

    @property
    def activated_at(self) -> float | None:
        return self._required("activatedAt")

    @property
    def duration(self) -> float | None:
        return self._required("duration")

    @property
    def is_active(self) -> bool:
        return self._required("isActive")


class SirensPatchRequest(Model):
    """SirensPatchRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        led_settings: SirenLedSettingsExternal | Unset = UNSET,
        name: str | Unset = UNSET,
        volume: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "ledSettings": led_settings,
                "name": name,
                "volume": volume,
            }
        )

    @property
    def led_settings(self) -> SirenLedSettingsExternal | None:
        return self._optional("ledSettings", SirenLedSettingsExternal.from_raw)

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def volume(self) -> int | None:
        return self._optional("volume")


class SirensPlayRequest(Model):
    """SirensPlayRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        duration: float | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "duration": duration,
            }
        )

    @property
    def duration(self) -> float | None:
        return self._optional("duration")


class SirensTestSoundRequest(Model):
    """SirensTestSoundRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        volume: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "volume": volume,
            }
        )

    @property
    def volume(self) -> int | None:
        return self._optional("volume")


class SmartDetectSettings(Model):
    """SmartDetectSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        audio_types: list[AudioType | str],
        object_types: list[ObjectType | str],
    ) -> None:
        super().__init__(
            {
                "audioTypes": audio_types,
                "objectTypes": object_types,
            }
        )

    @property
    def audio_types(self) -> list[AudioType | str]:
        return self._required("audioTypes", list_of(open_enum(AudioType)))

    @property
    def object_types(self) -> list[ObjectType | str]:
        return self._required("objectTypes", list_of(open_enum(ObjectType)))


class SnapshotChannel(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    MAIN = "main"
    PACKAGE = "package"


class Speaker(Model):
    """Speaker object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        feature_flags: SpeakerFeatureFlags,
        guid: str | None,
        id: str,
        is_mic_enabled: bool,
        mac: str,
        mic_volume: int,
        name: str | None,
        speaker_state: SpeakerState,
        state: DeviceState | str,
        type: str | None,
        volume: int,
        model_key: str = "speaker",
    ) -> None:
        super().__init__(
            {
                "featureFlags": feature_flags,
                "guid": guid,
                "id": id,
                "isMicEnabled": is_mic_enabled,
                "mac": mac,
                "micVolume": mic_volume,
                "modelKey": model_key,
                "name": name,
                "speakerState": speaker_state,
                "state": state,
                "type": type,
                "volume": volume,
            }
        )

    @property
    def feature_flags(self) -> SpeakerFeatureFlags:
        return self._required("featureFlags", SpeakerFeatureFlags.from_raw)

    @property
    def guid(self) -> str | None:
        return self._required("guid")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def is_mic_enabled(self) -> bool:
        return self._required("isMicEnabled")

    @property
    def mac(self) -> str:
        return self._required("mac")

    @property
    def mic_volume(self) -> int:
        return self._required("micVolume")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def name(self) -> str | None:
        return self._required("name")

    @property
    def speaker_state(self) -> SpeakerState:
        return self._required("speakerState", SpeakerState.from_raw)

    @property
    def state(self) -> DeviceState | str:
        return self._required("state", open_enum(DeviceState))

    @property
    def type(self) -> str | None:
        return self._required("type")

    @property
    def volume(self) -> int:
        return self._required("volume")


class SpeakerFeatureFlags(Model):
    """SpeakerFeatureFlags object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        has_mic: bool,
    ) -> None:
        super().__init__(
            {
                "hasMic": has_mic,
            }
        )

    @property
    def has_mic(self) -> bool:
        return self._required("hasMic")


class SpeakerState(Model):
    """SpeakerState object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        mode: SpeakerStateMode | str,
        status: SpeakerStateStatus | str,
    ) -> None:
        super().__init__(
            {
                "mode": mode,
                "status": status,
            }
        )

    @property
    def mode(self) -> SpeakerStateMode | str:
        return self._required("mode", open_enum(SpeakerStateMode))

    @property
    def status(self) -> SpeakerStateStatus | str:
        return self._required("status", open_enum(SpeakerStateStatus))


class SpeakerStateMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    LISTEN = "listen"
    TALK = "talk"


class SpeakerStateStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    IDLE = "idle"
    STREAMING = "streaming"
    PLAYING = "playing"
    TTS_PLAYING = "tts_playing"
    UPLOADING = "uploading"


class SpeakersPatchRequest(Model):
    """SpeakersPatchRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_mic_enabled: bool | Unset = UNSET,
        mic_volume: int | Unset = UNSET,
        name: str | Unset = UNSET,
        volume: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "isMicEnabled": is_mic_enabled,
                "micVolume": mic_volume,
                "name": name,
                "volume": volume,
            }
        )

    @property
    def is_mic_enabled(self) -> bool | None:
        return self._optional("isMicEnabled")

    @property
    def mic_volume(self) -> int | None:
        return self._optional("micVolume")

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def volume(self) -> int | None:
        return self._optional("volume")


class SpeakersTestSoundRequest(Model):
    """SpeakersTestSoundRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        volume: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "volume": volume,
            }
        )

    @property
    def volume(self) -> int | None:
        return self._optional("volume")


class TalkbackSession(Model):
    """TalkbackSession object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        bits_per_sample: int,
        codec: str,
        sampling_rate: int,
        url: str,
    ) -> None:
        super().__init__(
            {
                "bitsPerSample": bits_per_sample,
                "codec": codec,
                "samplingRate": sampling_rate,
                "url": url,
            }
        )

    @property
    def bits_per_sample(self) -> int:
        return self._required("bitsPerSample")

    @property
    def codec(self) -> str:
        return self._required("codec")

    @property
    def sampling_rate(self) -> int:
        return self._required("samplingRate")

    @property
    def url(self) -> str:
        return self._required("url")


class TemperatureSettings(Model):
    """TemperatureSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        high_threshold: float | None | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        low_threshold: float | None | Unset = UNSET,
        margin: float | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "highThreshold": high_threshold,
                "isEnabled": is_enabled,
                "lowThreshold": low_threshold,
                "margin": margin,
            }
        )

    @property
    def high_threshold(self) -> float | None:
        return self._optional("highThreshold")

    @property
    def is_enabled(self) -> bool | None:
        return self._optional("isEnabled")

    @property
    def low_threshold(self) -> float | None:
        return self._optional("lowThreshold")

    @property
    def margin(self) -> float | None:
        return self._optional("margin")


class UlpUser(Model):
    """UlpUser object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        email: str,
        first_name: str,
        full_name: str,
        id: str,
        last_name: str,
        status: UlpUserStatus | str,
        model_key: str = "ulpUser",
    ) -> None:
        super().__init__(
            {
                "email": email,
                "firstName": first_name,
                "fullName": full_name,
                "id": id,
                "lastName": last_name,
                "modelKey": model_key,
                "status": status,
            }
        )

    @property
    def email(self) -> str:
        return self._required("email")

    @property
    def first_name(self) -> str:
        return self._required("firstName")

    @property
    def full_name(self) -> str:
        return self._required("fullName")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def last_name(self) -> str:
        return self._required("lastName")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def status(self) -> UlpUserStatus | str:
        return self._required("status", open_enum(UlpUserStatus))


class UlpUserStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ACTIVE = "ACTIVE"
    DEACTIVATED = "DEACTIVATED"


class User(Model):
    """User object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        email: str | None,
        first_name: str | None,
        id: str,
        last_name: str | None,
        name: str,
        ucore_user_id: str | None,
        model_key: str = "user",
    ) -> None:
        super().__init__(
            {
                "email": email,
                "firstName": first_name,
                "id": id,
                "lastName": last_name,
                "modelKey": model_key,
                "name": name,
                "ucoreUserId": ucore_user_id,
            }
        )

    @property
    def email(self) -> str | None:
        return self._required("email")

    @property
    def first_name(self) -> str | None:
        return self._required("firstName")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def last_name(self) -> str | None:
        return self._required("lastName")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def ucore_user_id(self) -> str | None:
        return self._required("ucoreUserId")


class VideoMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DEFAULT = "default"
    HIGH_FPS = "highFps"
    SPORT = "sport"
    SLOW_SHUTTER = "slowShutter"
    LPR_REFLEX = "lprReflex"
    LPR_NONE_REFLEX = "lprNoneReflex"
    ANTI_FLICKER = "antiFlicker"


class Viewer(Model):
    """Viewer object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        guid: str | None,
        id: str,
        liveview: str | None,
        mac: str,
        name: str | None,
        state: DeviceState | str,
        stream_limit: float,
        type: str | None,
        model_key: str = "viewer",
    ) -> None:
        super().__init__(
            {
                "guid": guid,
                "id": id,
                "liveview": liveview,
                "mac": mac,
                "modelKey": model_key,
                "name": name,
                "state": state,
                "streamLimit": stream_limit,
                "type": type,
            }
        )

    @property
    def guid(self) -> str | None:
        return self._required("guid")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def liveview(self) -> str | None:
        return self._required("liveview")

    @property
    def mac(self) -> str:
        return self._required("mac")

    @property
    def model_key(self) -> str:
        return self._required("modelKey")

    @property
    def name(self) -> str | None:
        return self._required("name")

    @property
    def state(self) -> DeviceState | str:
        return self._required("state", open_enum(DeviceState))

    @property
    def stream_limit(self) -> float:
        return self._required("streamLimit")

    @property
    def type(self) -> str | None:
        return self._required("type")


class ViewersPatchRequest(Model):
    """ViewersPatchRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        liveview: str | None | Unset = UNSET,
        name: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "liveview": liveview,
                "name": name,
            }
        )

    @property
    def liveview(self) -> str | None:
        return self._optional("liveview")

    @property
    def name(self) -> str | None:
        return self._optional("name")


class WirelessBatteryStatus(Model):
    """WirelessBatteryStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_low: bool,
        percentage: float | None,
    ) -> None:
        super().__init__(
            {
                "isLow": is_low,
                "percentage": percentage,
            }
        )

    @property
    def is_low(self) -> bool:
        return self._required("isLow")

    @property
    def percentage(self) -> float | None:
        return self._required("percentage")


class WirelessConnectionState(Model):
    """WirelessConnectionState object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        battery_status: WirelessBatteryStatus,
        bridge: str | None,
        signal_state: SignalState,
    ) -> None:
        super().__init__(
            {
                "batteryStatus": battery_status,
                "bridge": bridge,
                "signalState": signal_state,
            }
        )

    @property
    def battery_status(self) -> WirelessBatteryStatus:
        return self._required("batteryStatus", WirelessBatteryStatus.from_raw)

    @property
    def bridge(self) -> str | None:
        return self._required("bridge")

    @property
    def signal_state(self) -> SignalState:
        return self._required("signalState", SignalState.from_raw)


Event = Union[
    AlarmHubBatteryConnectedEvent,
    AlarmHubBatteryLowEvent,
    AlarmHubButtonPressEvent,
    AlarmHubDeviceTamperEvent,
    AlarmHubEntryClosedEvent,
    AlarmHubEntryOpenedEvent,
    AlarmHubGlassBreakEvent,
    AlarmHubMotionEvent,
    AlarmHubRelaySwitchedEvent,
    AlarmHubSmokeEvent,
    AlarmHubTamperEvent,
    CameraDigitalInputChangedEvent,
    CameraMotionEvent,
    CameraSmartDetectAudioEvent,
    CameraSmartDetectLineEvent,
    CameraSmartDetectLoiterEvent,
    CameraSmartDetectZoneEvent,
    FingerprintIdentifiedEvent,
    LightMotionEvent,
    NfcCardScannedEvent,
    RelayInputChangedEvent,
    RingEvent,
    SensorAlarmEvent,
    SensorBatteryLowEvent,
    SensorButtonPressedEvent,
    SensorClosedEvent,
    SensorCoFaultEvent,
    SensorExtremeValueEvent,
    SensorMotionEvent,
    SensorOpenEvent,
    SensorSmokeBatteryLowEvent,
    SensorSmokeEndOfLifeEvent,
    SensorSmokeFaultEvent,
    SensorSmokeNeedsCleaningEvent,
    SensorSmokeTestEvent,
    SensorTamperEvent,
    SensorVapeEvent,
    SensorWaterLeakEvent,
    UnknownVariant,
]
ExternalArmProfileDay = Union[ExternalArmProfileDayAllDay, ExternalArmProfileDayIntervals, UnknownVariant]
ExternalArmProfileDayPatch = Union[
    ExternalArmProfileDayPatchAllDay, ExternalArmProfileDayPatchIntervals, UnknownVariant
]
ExternalArmProfileDayRequest = Union[
    ExternalArmProfileDayRequestAllDay, ExternalArmProfileDayRequestIntervals, UnknownVariant
]
GetSubscribeEventsResponse = Union[EventAdd, EventUpdate, UnknownVariant]
LcdMessage = Union[
    LcdMessageCustomMessage, LcdMessageDoNotDisturb, LcdMessageImage, LcdMessageLeavePackageAtDoor, UnknownVariant
]
