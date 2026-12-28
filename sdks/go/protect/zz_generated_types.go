// Code generated from the official UniFi Protect API v7.4.119. DO NOT EDIT.

package protect

import (
	"encoding/json"
	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"
)

// APIVersion is the contract version this package was generated from.
const APIVersion = "v7.4.119"

// AlarmHubBatteryConnectedEvent is an API object.
type AlarmHubBatteryConnectedEvent struct {
	Device   string   `json:"device"`
	End      *float64 `json:"end,omitzero"`
	ID       string   `json:"id"`
	ModelKey string   `json:"modelKey"`
	Start    float64  `json:"start"`
	Type     string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubBatteryConnectedEvent) UnmarshalJSON(data []byte) error {
	type plain AlarmHubBatteryConnectedEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubBatteryConnectedEvent) MarshalJSON() ([]byte, error) {
	type plain AlarmHubBatteryConnectedEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "alarmHubBatteryConnected"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubBatteryLowEvent is an API object.
type AlarmHubBatteryLowEvent struct {
	Device   string   `json:"device"`
	End      *float64 `json:"end,omitzero"`
	ID       string   `json:"id"`
	ModelKey string   `json:"modelKey"`
	Start    float64  `json:"start"`
	Type     string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubBatteryLowEvent) UnmarshalJSON(data []byte) error {
	type plain AlarmHubBatteryLowEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubBatteryLowEvent) MarshalJSON() ([]byte, error) {
	type plain AlarmHubBatteryLowEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "alarmHubBatteryLow"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubButtonPressEvent is an API object.
type AlarmHubButtonPressEvent struct {
	Device   string                            `json:"device"`
	End      *float64                          `json:"end,omitzero"`
	ID       string                            `json:"id"`
	Metadata *AlarmHubButtonPressEventMetadata `json:"metadata,omitzero"`
	ModelKey string                            `json:"modelKey"`
	Start    float64                           `json:"start"`
	Type     string                            `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubButtonPressEvent) UnmarshalJSON(data []byte) error {
	type plain AlarmHubButtonPressEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubButtonPressEvent) MarshalJSON() ([]byte, error) {
	type plain AlarmHubButtonPressEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "alarmHubButtonPress"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubButtonPressEventMetadata is an API object.
type AlarmHubButtonPressEventMetadata struct {
	AlarmType  AlarmHubButtonPressEventMetadataAlarmType  `json:"alarmType"`
	Button     AlarmHubButtonPressEventMetadataButton     `json:"button"`
	DeviceID   AlarmHubButtonPressEventMetadataDeviceID   `json:"deviceId"`
	DeviceName AlarmHubButtonPressEventMetadataDeviceName `json:"deviceName"`
	Pin        AlarmHubButtonPressEventMetadataPin        `json:"pin"`
	Status     AlarmHubButtonPressEventMetadataStatus     `json:"status"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubButtonPressEventMetadata) UnmarshalJSON(data []byte) error {
	type plain AlarmHubButtonPressEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubButtonPressEventMetadata) MarshalJSON() ([]byte, error) {
	type plain AlarmHubButtonPressEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubButtonPressEventMetadataAlarmType is an API object.
type AlarmHubButtonPressEventMetadataAlarmType struct {
	Text AlarmHubButtonPressEventMetadataAlarmTypeText `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubButtonPressEventMetadataAlarmType) UnmarshalJSON(data []byte) error {
	type plain AlarmHubButtonPressEventMetadataAlarmType
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubButtonPressEventMetadataAlarmType) MarshalJSON() ([]byte, error) {
	type plain AlarmHubButtonPressEventMetadataAlarmType
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubButtonPressEventMetadataAlarmTypeText lists the known values. Newer values are kept as they are.
type AlarmHubButtonPressEventMetadataAlarmTypeText string

const (
	AlarmHubButtonPressEventMetadataAlarmTypeTextSmoke             AlarmHubButtonPressEventMetadataAlarmTypeText = "smoke"
	AlarmHubButtonPressEventMetadataAlarmTypeTextCo                AlarmHubButtonPressEventMetadataAlarmTypeText = "CO"
	AlarmHubButtonPressEventMetadataAlarmTypeTextGlassBreak        AlarmHubButtonPressEventMetadataAlarmTypeText = "glassBreak"
	AlarmHubButtonPressEventMetadataAlarmTypeTextSensorButtonPress AlarmHubButtonPressEventMetadataAlarmTypeText = "sensorButtonPress"
	AlarmHubButtonPressEventMetadataAlarmTypeTextTamper            AlarmHubButtonPressEventMetadataAlarmTypeText = "tamper"
	AlarmHubButtonPressEventMetadataAlarmTypeTextShort             AlarmHubButtonPressEventMetadataAlarmTypeText = "short"
	AlarmHubButtonPressEventMetadataAlarmTypeTextCut               AlarmHubButtonPressEventMetadataAlarmTypeText = "cut"
)

// AlarmHubButtonPressEventMetadataButton is an API object.
type AlarmHubButtonPressEventMetadataButton struct {
	Text AlarmHubButtonPressEventMetadataButtonText `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubButtonPressEventMetadataButton) UnmarshalJSON(data []byte) error {
	type plain AlarmHubButtonPressEventMetadataButton
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubButtonPressEventMetadataButton) MarshalJSON() ([]byte, error) {
	type plain AlarmHubButtonPressEventMetadataButton
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubButtonPressEventMetadataButtonText lists the known values. Newer values are kept as they are.
type AlarmHubButtonPressEventMetadataButtonText string

const (
	AlarmHubButtonPressEventMetadataButtonTextFunction       AlarmHubButtonPressEventMetadataButtonText = "function"
	AlarmHubButtonPressEventMetadataButtonTextAlarmHubButton AlarmHubButtonPressEventMetadataButtonText = "alarmHubButton"
	AlarmHubButtonPressEventMetadataButtonTextArm            AlarmHubButtonPressEventMetadataButtonText = "arm"
	AlarmHubButtonPressEventMetadataButtonTextDisarm         AlarmHubButtonPressEventMetadataButtonText = "disarm"
	AlarmHubButtonPressEventMetadataButtonTextNight          AlarmHubButtonPressEventMetadataButtonText = "night"
	AlarmHubButtonPressEventMetadataButtonTextPanic          AlarmHubButtonPressEventMetadataButtonText = "panic"
	AlarmHubButtonPressEventMetadataButtonTextLeft           AlarmHubButtonPressEventMetadataButtonText = "left"
	AlarmHubButtonPressEventMetadataButtonTextRight          AlarmHubButtonPressEventMetadataButtonText = "right"
	AlarmHubButtonPressEventMetadataButtonTextInput1         AlarmHubButtonPressEventMetadataButtonText = "input1"
	AlarmHubButtonPressEventMetadataButtonTextInput2         AlarmHubButtonPressEventMetadataButtonText = "input2"
	AlarmHubButtonPressEventMetadataButtonTextMain           AlarmHubButtonPressEventMetadataButtonText = "main"
)

// AlarmHubButtonPressEventMetadataDeviceID is an API object.
type AlarmHubButtonPressEventMetadataDeviceID struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubButtonPressEventMetadataDeviceID) UnmarshalJSON(data []byte) error {
	type plain AlarmHubButtonPressEventMetadataDeviceID
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubButtonPressEventMetadataDeviceID) MarshalJSON() ([]byte, error) {
	type plain AlarmHubButtonPressEventMetadataDeviceID
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubButtonPressEventMetadataDeviceName is an API object.
type AlarmHubButtonPressEventMetadataDeviceName struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubButtonPressEventMetadataDeviceName) UnmarshalJSON(data []byte) error {
	type plain AlarmHubButtonPressEventMetadataDeviceName
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubButtonPressEventMetadataDeviceName) MarshalJSON() ([]byte, error) {
	type plain AlarmHubButtonPressEventMetadataDeviceName
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubButtonPressEventMetadataPin is an API object.
type AlarmHubButtonPressEventMetadataPin struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubButtonPressEventMetadataPin) UnmarshalJSON(data []byte) error {
	type plain AlarmHubButtonPressEventMetadataPin
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubButtonPressEventMetadataPin) MarshalJSON() ([]byte, error) {
	type plain AlarmHubButtonPressEventMetadataPin
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubButtonPressEventMetadataStatus is an API object.
type AlarmHubButtonPressEventMetadataStatus struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubButtonPressEventMetadataStatus) UnmarshalJSON(data []byte) error {
	type plain AlarmHubButtonPressEventMetadataStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubButtonPressEventMetadataStatus) MarshalJSON() ([]byte, error) {
	type plain AlarmHubButtonPressEventMetadataStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubDeviceTamperEvent is an API object.
type AlarmHubDeviceTamperEvent struct {
	Device   string                             `json:"device"`
	End      *float64                           `json:"end,omitzero"`
	ID       string                             `json:"id"`
	Metadata *AlarmHubDeviceTamperEventMetadata `json:"metadata,omitzero"`
	ModelKey string                             `json:"modelKey"`
	Start    float64                            `json:"start"`
	Type     string                             `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubDeviceTamperEvent) UnmarshalJSON(data []byte) error {
	type plain AlarmHubDeviceTamperEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubDeviceTamperEvent) MarshalJSON() ([]byte, error) {
	type plain AlarmHubDeviceTamperEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "alarmHubDeviceTamper"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubDeviceTamperEventMetadata is an API object.
type AlarmHubDeviceTamperEventMetadata struct {
	DeviceID   AlarmHubDeviceTamperEventMetadataDeviceID    `json:"deviceId"`
	DeviceName *AlarmHubDeviceTamperEventMetadataDeviceName `json:"deviceName,omitzero"`
	Status     AlarmHubDeviceTamperEventMetadataStatus      `json:"status"`
	UserName   *string                                      `json:"userName,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubDeviceTamperEventMetadata) UnmarshalJSON(data []byte) error {
	type plain AlarmHubDeviceTamperEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubDeviceTamperEventMetadata) MarshalJSON() ([]byte, error) {
	type plain AlarmHubDeviceTamperEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubDeviceTamperEventMetadataDeviceID is an API object.
type AlarmHubDeviceTamperEventMetadataDeviceID struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubDeviceTamperEventMetadataDeviceID) UnmarshalJSON(data []byte) error {
	type plain AlarmHubDeviceTamperEventMetadataDeviceID
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubDeviceTamperEventMetadataDeviceID) MarshalJSON() ([]byte, error) {
	type plain AlarmHubDeviceTamperEventMetadataDeviceID
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubDeviceTamperEventMetadataDeviceName is an API object.
type AlarmHubDeviceTamperEventMetadataDeviceName struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubDeviceTamperEventMetadataDeviceName) UnmarshalJSON(data []byte) error {
	type plain AlarmHubDeviceTamperEventMetadataDeviceName
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubDeviceTamperEventMetadataDeviceName) MarshalJSON() ([]byte, error) {
	type plain AlarmHubDeviceTamperEventMetadataDeviceName
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubDeviceTamperEventMetadataStatus is an API object.
type AlarmHubDeviceTamperEventMetadataStatus struct {
	Text AlarmHubDeviceTamperEventMetadataStatusText `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubDeviceTamperEventMetadataStatus) UnmarshalJSON(data []byte) error {
	type plain AlarmHubDeviceTamperEventMetadataStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubDeviceTamperEventMetadataStatus) MarshalJSON() ([]byte, error) {
	type plain AlarmHubDeviceTamperEventMetadataStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubDeviceTamperEventMetadataStatusText lists the known values. Newer values are kept as they are.
type AlarmHubDeviceTamperEventMetadataStatusText string

const (
	AlarmHubDeviceTamperEventMetadataStatusTextTampered AlarmHubDeviceTamperEventMetadataStatusText = "tampered"
	AlarmHubDeviceTamperEventMetadataStatusTextRestored AlarmHubDeviceTamperEventMetadataStatusText = "restored"
)

// AlarmHubEntryClosedEvent is an API object.
type AlarmHubEntryClosedEvent struct {
	Device   string                            `json:"device"`
	End      *float64                          `json:"end,omitzero"`
	ID       string                            `json:"id"`
	Metadata *AlarmHubEntryClosedEventMetadata `json:"metadata,omitzero"`
	ModelKey string                            `json:"modelKey"`
	Start    float64                           `json:"start"`
	Type     string                            `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubEntryClosedEvent) UnmarshalJSON(data []byte) error {
	type plain AlarmHubEntryClosedEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubEntryClosedEvent) MarshalJSON() ([]byte, error) {
	type plain AlarmHubEntryClosedEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "alarmHubEntryClosed"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubEntryClosedEventMetadata is an API object.
type AlarmHubEntryClosedEventMetadata struct {
	DeviceID   AlarmHubEntryClosedEventMetadataDeviceID   `json:"deviceId"`
	DeviceName AlarmHubEntryClosedEventMetadataDeviceName `json:"deviceName"`
	Pin        AlarmHubEntryClosedEventMetadataPin        `json:"pin"`
	Status     AlarmHubEntryClosedEventMetadataStatus     `json:"status"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubEntryClosedEventMetadata) UnmarshalJSON(data []byte) error {
	type plain AlarmHubEntryClosedEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubEntryClosedEventMetadata) MarshalJSON() ([]byte, error) {
	type plain AlarmHubEntryClosedEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubEntryClosedEventMetadataDeviceID is an API object.
type AlarmHubEntryClosedEventMetadataDeviceID struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubEntryClosedEventMetadataDeviceID) UnmarshalJSON(data []byte) error {
	type plain AlarmHubEntryClosedEventMetadataDeviceID
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubEntryClosedEventMetadataDeviceID) MarshalJSON() ([]byte, error) {
	type plain AlarmHubEntryClosedEventMetadataDeviceID
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubEntryClosedEventMetadataDeviceName is an API object.
type AlarmHubEntryClosedEventMetadataDeviceName struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubEntryClosedEventMetadataDeviceName) UnmarshalJSON(data []byte) error {
	type plain AlarmHubEntryClosedEventMetadataDeviceName
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubEntryClosedEventMetadataDeviceName) MarshalJSON() ([]byte, error) {
	type plain AlarmHubEntryClosedEventMetadataDeviceName
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubEntryClosedEventMetadataPin is an API object.
type AlarmHubEntryClosedEventMetadataPin struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubEntryClosedEventMetadataPin) UnmarshalJSON(data []byte) error {
	type plain AlarmHubEntryClosedEventMetadataPin
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubEntryClosedEventMetadataPin) MarshalJSON() ([]byte, error) {
	type plain AlarmHubEntryClosedEventMetadataPin
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubEntryClosedEventMetadataStatus is an API object.
type AlarmHubEntryClosedEventMetadataStatus struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubEntryClosedEventMetadataStatus) UnmarshalJSON(data []byte) error {
	type plain AlarmHubEntryClosedEventMetadataStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubEntryClosedEventMetadataStatus) MarshalJSON() ([]byte, error) {
	type plain AlarmHubEntryClosedEventMetadataStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubEntryOpenedEvent is an API object.
type AlarmHubEntryOpenedEvent struct {
	Device   string                            `json:"device"`
	End      *float64                          `json:"end,omitzero"`
	ID       string                            `json:"id"`
	Metadata *AlarmHubEntryOpenedEventMetadata `json:"metadata,omitzero"`
	ModelKey string                            `json:"modelKey"`
	Start    float64                           `json:"start"`
	Type     string                            `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubEntryOpenedEvent) UnmarshalJSON(data []byte) error {
	type plain AlarmHubEntryOpenedEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubEntryOpenedEvent) MarshalJSON() ([]byte, error) {
	type plain AlarmHubEntryOpenedEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "alarmHubEntryOpened"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubEntryOpenedEventMetadata is an API object.
type AlarmHubEntryOpenedEventMetadata struct {
	DeviceID   AlarmHubEntryOpenedEventMetadataDeviceID   `json:"deviceId"`
	DeviceName AlarmHubEntryOpenedEventMetadataDeviceName `json:"deviceName"`
	Pin        AlarmHubEntryOpenedEventMetadataPin        `json:"pin"`
	Status     AlarmHubEntryOpenedEventMetadataStatus     `json:"status"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubEntryOpenedEventMetadata) UnmarshalJSON(data []byte) error {
	type plain AlarmHubEntryOpenedEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubEntryOpenedEventMetadata) MarshalJSON() ([]byte, error) {
	type plain AlarmHubEntryOpenedEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubEntryOpenedEventMetadataDeviceID is an API object.
type AlarmHubEntryOpenedEventMetadataDeviceID struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubEntryOpenedEventMetadataDeviceID) UnmarshalJSON(data []byte) error {
	type plain AlarmHubEntryOpenedEventMetadataDeviceID
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubEntryOpenedEventMetadataDeviceID) MarshalJSON() ([]byte, error) {
	type plain AlarmHubEntryOpenedEventMetadataDeviceID
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubEntryOpenedEventMetadataDeviceName is an API object.
type AlarmHubEntryOpenedEventMetadataDeviceName struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubEntryOpenedEventMetadataDeviceName) UnmarshalJSON(data []byte) error {
	type plain AlarmHubEntryOpenedEventMetadataDeviceName
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubEntryOpenedEventMetadataDeviceName) MarshalJSON() ([]byte, error) {
	type plain AlarmHubEntryOpenedEventMetadataDeviceName
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubEntryOpenedEventMetadataPin is an API object.
type AlarmHubEntryOpenedEventMetadataPin struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubEntryOpenedEventMetadataPin) UnmarshalJSON(data []byte) error {
	type plain AlarmHubEntryOpenedEventMetadataPin
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubEntryOpenedEventMetadataPin) MarshalJSON() ([]byte, error) {
	type plain AlarmHubEntryOpenedEventMetadataPin
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubEntryOpenedEventMetadataStatus is an API object.
type AlarmHubEntryOpenedEventMetadataStatus struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubEntryOpenedEventMetadataStatus) UnmarshalJSON(data []byte) error {
	type plain AlarmHubEntryOpenedEventMetadataStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubEntryOpenedEventMetadataStatus) MarshalJSON() ([]byte, error) {
	type plain AlarmHubEntryOpenedEventMetadataStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubGlassBreakEvent is an API object.
type AlarmHubGlassBreakEvent struct {
	Device   string                           `json:"device"`
	End      *float64                         `json:"end,omitzero"`
	ID       string                           `json:"id"`
	Metadata *AlarmHubGlassBreakEventMetadata `json:"metadata,omitzero"`
	ModelKey string                           `json:"modelKey"`
	Start    float64                          `json:"start"`
	Type     string                           `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubGlassBreakEvent) UnmarshalJSON(data []byte) error {
	type plain AlarmHubGlassBreakEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubGlassBreakEvent) MarshalJSON() ([]byte, error) {
	type plain AlarmHubGlassBreakEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "alarmHubGlassBreak"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubGlassBreakEventMetadata is an API object.
type AlarmHubGlassBreakEventMetadata struct {
	AlarmType  AlarmHubGlassBreakEventMetadataAlarmType  `json:"alarmType"`
	DeviceID   AlarmHubGlassBreakEventMetadataDeviceID   `json:"deviceId"`
	DeviceName AlarmHubGlassBreakEventMetadataDeviceName `json:"deviceName"`
	Pin        AlarmHubGlassBreakEventMetadataPin        `json:"pin"`
	Status     AlarmHubGlassBreakEventMetadataStatus     `json:"status"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubGlassBreakEventMetadata) UnmarshalJSON(data []byte) error {
	type plain AlarmHubGlassBreakEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubGlassBreakEventMetadata) MarshalJSON() ([]byte, error) {
	type plain AlarmHubGlassBreakEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubGlassBreakEventMetadataAlarmType is an API object.
type AlarmHubGlassBreakEventMetadataAlarmType struct {
	Text AlarmHubGlassBreakEventMetadataAlarmTypeText `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubGlassBreakEventMetadataAlarmType) UnmarshalJSON(data []byte) error {
	type plain AlarmHubGlassBreakEventMetadataAlarmType
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubGlassBreakEventMetadataAlarmType) MarshalJSON() ([]byte, error) {
	type plain AlarmHubGlassBreakEventMetadataAlarmType
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubGlassBreakEventMetadataAlarmTypeText lists the known values. Newer values are kept as they are.
type AlarmHubGlassBreakEventMetadataAlarmTypeText string

const (
	AlarmHubGlassBreakEventMetadataAlarmTypeTextSmoke             AlarmHubGlassBreakEventMetadataAlarmTypeText = "smoke"
	AlarmHubGlassBreakEventMetadataAlarmTypeTextCo                AlarmHubGlassBreakEventMetadataAlarmTypeText = "CO"
	AlarmHubGlassBreakEventMetadataAlarmTypeTextGlassBreak        AlarmHubGlassBreakEventMetadataAlarmTypeText = "glassBreak"
	AlarmHubGlassBreakEventMetadataAlarmTypeTextSensorButtonPress AlarmHubGlassBreakEventMetadataAlarmTypeText = "sensorButtonPress"
	AlarmHubGlassBreakEventMetadataAlarmTypeTextTamper            AlarmHubGlassBreakEventMetadataAlarmTypeText = "tamper"
	AlarmHubGlassBreakEventMetadataAlarmTypeTextShort             AlarmHubGlassBreakEventMetadataAlarmTypeText = "short"
	AlarmHubGlassBreakEventMetadataAlarmTypeTextCut               AlarmHubGlassBreakEventMetadataAlarmTypeText = "cut"
)

// AlarmHubGlassBreakEventMetadataDeviceID is an API object.
type AlarmHubGlassBreakEventMetadataDeviceID struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubGlassBreakEventMetadataDeviceID) UnmarshalJSON(data []byte) error {
	type plain AlarmHubGlassBreakEventMetadataDeviceID
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubGlassBreakEventMetadataDeviceID) MarshalJSON() ([]byte, error) {
	type plain AlarmHubGlassBreakEventMetadataDeviceID
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubGlassBreakEventMetadataDeviceName is an API object.
type AlarmHubGlassBreakEventMetadataDeviceName struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubGlassBreakEventMetadataDeviceName) UnmarshalJSON(data []byte) error {
	type plain AlarmHubGlassBreakEventMetadataDeviceName
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubGlassBreakEventMetadataDeviceName) MarshalJSON() ([]byte, error) {
	type plain AlarmHubGlassBreakEventMetadataDeviceName
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubGlassBreakEventMetadataPin is an API object.
type AlarmHubGlassBreakEventMetadataPin struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubGlassBreakEventMetadataPin) UnmarshalJSON(data []byte) error {
	type plain AlarmHubGlassBreakEventMetadataPin
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubGlassBreakEventMetadataPin) MarshalJSON() ([]byte, error) {
	type plain AlarmHubGlassBreakEventMetadataPin
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubGlassBreakEventMetadataStatus is an API object.
type AlarmHubGlassBreakEventMetadataStatus struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubGlassBreakEventMetadataStatus) UnmarshalJSON(data []byte) error {
	type plain AlarmHubGlassBreakEventMetadataStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubGlassBreakEventMetadataStatus) MarshalJSON() ([]byte, error) {
	type plain AlarmHubGlassBreakEventMetadataStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubMotionEvent is an API object.
type AlarmHubMotionEvent struct {
	Device   string                       `json:"device"`
	End      *float64                     `json:"end,omitzero"`
	ID       string                       `json:"id"`
	Metadata *AlarmHubMotionEventMetadata `json:"metadata,omitzero"`
	ModelKey string                       `json:"modelKey"`
	Start    float64                      `json:"start"`
	Type     string                       `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubMotionEvent) UnmarshalJSON(data []byte) error {
	type plain AlarmHubMotionEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubMotionEvent) MarshalJSON() ([]byte, error) {
	type plain AlarmHubMotionEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "alarmHubMotion"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubMotionEventMetadata is an API object.
type AlarmHubMotionEventMetadata struct {
	DeviceID   AlarmHubMotionEventMetadataDeviceID   `json:"deviceId"`
	DeviceName AlarmHubMotionEventMetadataDeviceName `json:"deviceName"`
	Pin        AlarmHubMotionEventMetadataPin        `json:"pin"`
	Status     AlarmHubMotionEventMetadataStatus     `json:"status"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubMotionEventMetadata) UnmarshalJSON(data []byte) error {
	type plain AlarmHubMotionEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubMotionEventMetadata) MarshalJSON() ([]byte, error) {
	type plain AlarmHubMotionEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubMotionEventMetadataDeviceID is an API object.
type AlarmHubMotionEventMetadataDeviceID struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubMotionEventMetadataDeviceID) UnmarshalJSON(data []byte) error {
	type plain AlarmHubMotionEventMetadataDeviceID
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubMotionEventMetadataDeviceID) MarshalJSON() ([]byte, error) {
	type plain AlarmHubMotionEventMetadataDeviceID
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubMotionEventMetadataDeviceName is an API object.
type AlarmHubMotionEventMetadataDeviceName struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubMotionEventMetadataDeviceName) UnmarshalJSON(data []byte) error {
	type plain AlarmHubMotionEventMetadataDeviceName
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubMotionEventMetadataDeviceName) MarshalJSON() ([]byte, error) {
	type plain AlarmHubMotionEventMetadataDeviceName
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubMotionEventMetadataPin is an API object.
type AlarmHubMotionEventMetadataPin struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubMotionEventMetadataPin) UnmarshalJSON(data []byte) error {
	type plain AlarmHubMotionEventMetadataPin
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubMotionEventMetadataPin) MarshalJSON() ([]byte, error) {
	type plain AlarmHubMotionEventMetadataPin
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubMotionEventMetadataStatus is an API object.
type AlarmHubMotionEventMetadataStatus struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubMotionEventMetadataStatus) UnmarshalJSON(data []byte) error {
	type plain AlarmHubMotionEventMetadataStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubMotionEventMetadataStatus) MarshalJSON() ([]byte, error) {
	type plain AlarmHubMotionEventMetadataStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubRelaySwitchedEvent is an API object.
type AlarmHubRelaySwitchedEvent struct {
	Device   string   `json:"device"`
	End      *float64 `json:"end,omitzero"`
	ID       string   `json:"id"`
	ModelKey string   `json:"modelKey"`
	Start    float64  `json:"start"`
	Type     string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubRelaySwitchedEvent) UnmarshalJSON(data []byte) error {
	type plain AlarmHubRelaySwitchedEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubRelaySwitchedEvent) MarshalJSON() ([]byte, error) {
	type plain AlarmHubRelaySwitchedEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "alarmHubRelaySwitched"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubSmokeEvent is an API object.
type AlarmHubSmokeEvent struct {
	Device   string                      `json:"device"`
	End      *float64                    `json:"end,omitzero"`
	ID       string                      `json:"id"`
	Metadata *AlarmHubSmokeEventMetadata `json:"metadata,omitzero"`
	ModelKey string                      `json:"modelKey"`
	Start    float64                     `json:"start"`
	Type     string                      `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubSmokeEvent) UnmarshalJSON(data []byte) error {
	type plain AlarmHubSmokeEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubSmokeEvent) MarshalJSON() ([]byte, error) {
	type plain AlarmHubSmokeEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "alarmHubSmoke"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubSmokeEventMetadata is an API object.
type AlarmHubSmokeEventMetadata struct {
	AlarmType  AlarmHubSmokeEventMetadataAlarmType  `json:"alarmType"`
	DeviceID   AlarmHubSmokeEventMetadataDeviceID   `json:"deviceId"`
	DeviceName AlarmHubSmokeEventMetadataDeviceName `json:"deviceName"`
	Pin        AlarmHubSmokeEventMetadataPin        `json:"pin"`
	Status     AlarmHubSmokeEventMetadataStatus     `json:"status"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubSmokeEventMetadata) UnmarshalJSON(data []byte) error {
	type plain AlarmHubSmokeEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubSmokeEventMetadata) MarshalJSON() ([]byte, error) {
	type plain AlarmHubSmokeEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubSmokeEventMetadataAlarmType is an API object.
type AlarmHubSmokeEventMetadataAlarmType struct {
	Text AlarmHubSmokeEventMetadataAlarmTypeText `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubSmokeEventMetadataAlarmType) UnmarshalJSON(data []byte) error {
	type plain AlarmHubSmokeEventMetadataAlarmType
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubSmokeEventMetadataAlarmType) MarshalJSON() ([]byte, error) {
	type plain AlarmHubSmokeEventMetadataAlarmType
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubSmokeEventMetadataAlarmTypeText lists the known values. Newer values are kept as they are.
type AlarmHubSmokeEventMetadataAlarmTypeText string

const (
	AlarmHubSmokeEventMetadataAlarmTypeTextSmoke             AlarmHubSmokeEventMetadataAlarmTypeText = "smoke"
	AlarmHubSmokeEventMetadataAlarmTypeTextCo                AlarmHubSmokeEventMetadataAlarmTypeText = "CO"
	AlarmHubSmokeEventMetadataAlarmTypeTextGlassBreak        AlarmHubSmokeEventMetadataAlarmTypeText = "glassBreak"
	AlarmHubSmokeEventMetadataAlarmTypeTextSensorButtonPress AlarmHubSmokeEventMetadataAlarmTypeText = "sensorButtonPress"
	AlarmHubSmokeEventMetadataAlarmTypeTextTamper            AlarmHubSmokeEventMetadataAlarmTypeText = "tamper"
	AlarmHubSmokeEventMetadataAlarmTypeTextShort             AlarmHubSmokeEventMetadataAlarmTypeText = "short"
	AlarmHubSmokeEventMetadataAlarmTypeTextCut               AlarmHubSmokeEventMetadataAlarmTypeText = "cut"
)

// AlarmHubSmokeEventMetadataDeviceID is an API object.
type AlarmHubSmokeEventMetadataDeviceID struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubSmokeEventMetadataDeviceID) UnmarshalJSON(data []byte) error {
	type plain AlarmHubSmokeEventMetadataDeviceID
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubSmokeEventMetadataDeviceID) MarshalJSON() ([]byte, error) {
	type plain AlarmHubSmokeEventMetadataDeviceID
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubSmokeEventMetadataDeviceName is an API object.
type AlarmHubSmokeEventMetadataDeviceName struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubSmokeEventMetadataDeviceName) UnmarshalJSON(data []byte) error {
	type plain AlarmHubSmokeEventMetadataDeviceName
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubSmokeEventMetadataDeviceName) MarshalJSON() ([]byte, error) {
	type plain AlarmHubSmokeEventMetadataDeviceName
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubSmokeEventMetadataPin is an API object.
type AlarmHubSmokeEventMetadataPin struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubSmokeEventMetadataPin) UnmarshalJSON(data []byte) error {
	type plain AlarmHubSmokeEventMetadataPin
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubSmokeEventMetadataPin) MarshalJSON() ([]byte, error) {
	type plain AlarmHubSmokeEventMetadataPin
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubSmokeEventMetadataStatus is an API object.
type AlarmHubSmokeEventMetadataStatus struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubSmokeEventMetadataStatus) UnmarshalJSON(data []byte) error {
	type plain AlarmHubSmokeEventMetadataStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubSmokeEventMetadataStatus) MarshalJSON() ([]byte, error) {
	type plain AlarmHubSmokeEventMetadataStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatus is an API object.
type AlarmHubStatus struct {
	Armed                        AlarmHubStatusArmed                                        `json:"armed"`
	AuxiliaryPowerTerminalStatus map[string]AlarmHubStatusAuxiliaryPowerTerminalStatusValue `json:"auxiliaryPowerTerminalStatus,omitzero"`
	Battery                      *AlarmHubStatusBattery                                     `json:"battery,omitzero"`
	Buckboost                    AlarmHubStatusBuckboost                                    `json:"buckboost"`
	Connector                    *AlarmHubStatusConnector                                   `json:"connector,omitzero"`
	Cover                        *AlarmHubStatusCover                                       `json:"cover,omitzero"`
	CurrentMeterChannelStatus    map[string]AlarmHubStatusCurrentMeterChannelStatusValue    `json:"currentMeterChannelStatus"`
	CurrentMeterStatus           map[string]AlarmHubStatusCurrentMeterStatusValue           `json:"currentMeterStatus"`
	DeviceTamperStatus           *AlarmHubStatusDeviceTamperStatus                          `json:"deviceTamperStatus,omitzero"`
	EmergencyTerminalStatus      *AlarmHubStatusEmergencyTerminalStatus                     `json:"emergencyTerminalStatus,omitzero"`
	Input                        map[string]AlarmHubStatusInputValue                        `json:"input"`
	InputPower                   *AlarmHubStatusInputPower                                  `json:"inputPower,omitzero"`
	InputTerminalStatus          map[string]AlarmHubStatusInputTerminalStatusValue          `json:"inputTerminalStatus,omitzero"`
	Output                       map[string]AlarmHubStatusOutputValue                       `json:"output"`
	OutputTerminalStatus         map[string]AlarmHubStatusOutputTerminalStatusValue         `json:"outputTerminalStatus,omitzero"`
	Poeout                       *AlarmHubStatusPoeout                                      `json:"poeout,omitzero"`
	PowerMeter                   map[string]AlarmHubStatusPowerMeterValue                   `json:"powerMeter"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatus) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatus) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusArmed lists the known values. Newer values are kept as they are.
type AlarmHubStatusArmed string

const (
	AlarmHubStatusArmedOn  AlarmHubStatusArmed = "on"
	AlarmHubStatusArmedOff AlarmHubStatusArmed = "off"
)

// AlarmHubStatusAuxiliaryPowerTerminalStatusValue is an API object.
type AlarmHubStatusAuxiliaryPowerTerminalStatusValue struct {
	CurrentMa      *float64                                                      `json:"currentMa,omitzero"`
	LoadPercent    *float64                                                      `json:"loadPercent,omitzero"`
	MinusPinStatus AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus `json:"minusPinStatus"`
	PlusPinStatus  AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus  `json:"plusPinStatus"`
	Status         AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatus         `json:"status"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusAuxiliaryPowerTerminalStatusValue) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusAuxiliaryPowerTerminalStatusValue
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusAuxiliaryPowerTerminalStatusValue) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusAuxiliaryPowerTerminalStatusValue
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus lists the known values. Newer values are kept as they are.
type AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus string

const (
	AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatusDisabled     AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus = "disabled"
	AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatusIdle         AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus = "idle"
	AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatusNotConnected AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus = "not-connected"
	AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatusTamper       AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus = "tamper"
	AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatusTriggered    AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus = "triggered"
	AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatusCut          AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus = "cut"
	AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatusShort        AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus = "short"
)

// AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus lists the known values. Newer values are kept as they are.
type AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus string

const (
	AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatusDisabled     AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus = "disabled"
	AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatusIdle         AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus = "idle"
	AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatusNotConnected AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus = "not-connected"
	AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatusTamper       AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus = "tamper"
	AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatusTriggered    AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus = "triggered"
	AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatusCut          AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus = "cut"
	AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatusShort        AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus = "short"
)

// AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatus lists the known values. Newer values are kept as they are.
type AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatus string

const (
	AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatusNotConnected       AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatus = "not-connected"
	AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatusPartiallyConnected AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatus = "partially-connected"
	AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatusConnected          AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatus = "connected"
)

// AlarmHubStatusBattery is an API object.
type AlarmHubStatusBattery struct {
	BatteryStatus *AlarmHubStatusBatteryBatteryStatus `json:"batteryStatus,omitzero"`
	Charging      *AlarmHubStatusBatteryCharging      `json:"charging,omitzero"`
	Connection    *AlarmHubStatusBatteryConnection    `json:"connection,omitzero"`
	Voltage       *float64                            `json:"voltage,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusBattery) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusBattery
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusBattery) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusBattery
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusBatteryBatteryStatus lists the known values. Newer values are kept as they are.
type AlarmHubStatusBatteryBatteryStatus string

const (
	AlarmHubStatusBatteryBatteryStatusOk       AlarmHubStatusBatteryBatteryStatus = "ok"
	AlarmHubStatusBatteryBatteryStatusLow      AlarmHubStatusBatteryBatteryStatus = "low"
	AlarmHubStatusBatteryBatteryStatusCritical AlarmHubStatusBatteryBatteryStatus = "critical"
)

// AlarmHubStatusBatteryCharging lists the known values. Newer values are kept as they are.
type AlarmHubStatusBatteryCharging string

const (
	AlarmHubStatusBatteryChargingOn  AlarmHubStatusBatteryCharging = "on"
	AlarmHubStatusBatteryChargingOff AlarmHubStatusBatteryCharging = "off"
)

// AlarmHubStatusBatteryConnection lists the known values. Newer values are kept as they are.
type AlarmHubStatusBatteryConnection string

const (
	AlarmHubStatusBatteryConnectionConnected    AlarmHubStatusBatteryConnection = "connected"
	AlarmHubStatusBatteryConnectionDisconnected AlarmHubStatusBatteryConnection = "disconnected"
)

// AlarmHubStatusBuckboost lists the known values. Newer values are kept as they are.
type AlarmHubStatusBuckboost string

const (
	AlarmHubStatusBuckboostOn  AlarmHubStatusBuckboost = "on"
	AlarmHubStatusBuckboostOff AlarmHubStatusBuckboost = "off"
)

// AlarmHubStatusConnector is an API object.
type AlarmHubStatusConnector struct {
	N12v      map[string]AlarmHubStatusConnectorN12VValue  `json:"12v,omitzero"`
	Battery   *AlarmHubStatusConnectorBattery              `json:"battery,omitzero"`
	Emergency *AlarmHubStatusConnectorEmergency            `json:"emergency,omitzero"`
	Poeout    *AlarmHubStatusConnectorPoeout               `json:"poeout,omitzero"`
	Relay     map[string]AlarmHubStatusConnectorRelayValue `json:"relay,omitzero"`
	Tb        map[string]AlarmHubStatusConnectorTbValue    `json:"tb,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusConnector) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusConnector
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusConnector) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusConnector
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusConnectorBattery lists the known values. Newer values are kept as they are.
type AlarmHubStatusConnectorBattery string

const (
	AlarmHubStatusConnectorBatteryConnected    AlarmHubStatusConnectorBattery = "connected"
	AlarmHubStatusConnectorBatteryDisconnected AlarmHubStatusConnectorBattery = "disconnected"
)

// AlarmHubStatusConnectorEmergency is an API object.
type AlarmHubStatusConnectorEmergency struct {
	Plus  AlarmHubStatusConnectorEmergencyPlus  `json:"+"`
	Minus AlarmHubStatusConnectorEmergencyMinus `json:"-"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusConnectorEmergency) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusConnectorEmergency
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusConnectorEmergency) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusConnectorEmergency
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusConnectorEmergencyMinus lists the known values. Newer values are kept as they are.
type AlarmHubStatusConnectorEmergencyMinus string

const (
	AlarmHubStatusConnectorEmergencyMinusConnected    AlarmHubStatusConnectorEmergencyMinus = "connected"
	AlarmHubStatusConnectorEmergencyMinusDisconnected AlarmHubStatusConnectorEmergencyMinus = "disconnected"
)

// AlarmHubStatusConnectorEmergencyPlus lists the known values. Newer values are kept as they are.
type AlarmHubStatusConnectorEmergencyPlus string

const (
	AlarmHubStatusConnectorEmergencyPlusConnected    AlarmHubStatusConnectorEmergencyPlus = "connected"
	AlarmHubStatusConnectorEmergencyPlusDisconnected AlarmHubStatusConnectorEmergencyPlus = "disconnected"
)

// AlarmHubStatusConnectorN12VValue is an API object.
type AlarmHubStatusConnectorN12VValue struct {
	Plus  AlarmHubStatusConnectorN12VValuePlus  `json:"+"`
	Minus AlarmHubStatusConnectorN12VValueMinus `json:"-"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusConnectorN12VValue) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusConnectorN12VValue
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusConnectorN12VValue) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusConnectorN12VValue
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusConnectorN12VValueMinus lists the known values. Newer values are kept as they are.
type AlarmHubStatusConnectorN12VValueMinus string

const (
	AlarmHubStatusConnectorN12VValueMinusConnected    AlarmHubStatusConnectorN12VValueMinus = "connected"
	AlarmHubStatusConnectorN12VValueMinusDisconnected AlarmHubStatusConnectorN12VValueMinus = "disconnected"
)

// AlarmHubStatusConnectorN12VValuePlus lists the known values. Newer values are kept as they are.
type AlarmHubStatusConnectorN12VValuePlus string

const (
	AlarmHubStatusConnectorN12VValuePlusConnected    AlarmHubStatusConnectorN12VValuePlus = "connected"
	AlarmHubStatusConnectorN12VValuePlusDisconnected AlarmHubStatusConnectorN12VValuePlus = "disconnected"
)

// AlarmHubStatusConnectorPoeout lists the known values. Newer values are kept as they are.
type AlarmHubStatusConnectorPoeout string

const (
	AlarmHubStatusConnectorPoeoutConnected    AlarmHubStatusConnectorPoeout = "connected"
	AlarmHubStatusConnectorPoeoutDisconnected AlarmHubStatusConnectorPoeout = "disconnected"
)

// AlarmHubStatusConnectorRelayValue is an API object.
type AlarmHubStatusConnectorRelayValue struct {
	Com AlarmHubStatusConnectorRelayValueCom `json:"com"`
	Nc  AlarmHubStatusConnectorRelayValueNc  `json:"nc"`
	No  AlarmHubStatusConnectorRelayValueNo  `json:"no"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusConnectorRelayValue) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusConnectorRelayValue
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusConnectorRelayValue) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusConnectorRelayValue
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusConnectorRelayValueCom lists the known values. Newer values are kept as they are.
type AlarmHubStatusConnectorRelayValueCom string

const (
	AlarmHubStatusConnectorRelayValueComConnected    AlarmHubStatusConnectorRelayValueCom = "connected"
	AlarmHubStatusConnectorRelayValueComDisconnected AlarmHubStatusConnectorRelayValueCom = "disconnected"
)

// AlarmHubStatusConnectorRelayValueNc lists the known values. Newer values are kept as they are.
type AlarmHubStatusConnectorRelayValueNc string

const (
	AlarmHubStatusConnectorRelayValueNcConnected    AlarmHubStatusConnectorRelayValueNc = "connected"
	AlarmHubStatusConnectorRelayValueNcDisconnected AlarmHubStatusConnectorRelayValueNc = "disconnected"
)

// AlarmHubStatusConnectorRelayValueNo lists the known values. Newer values are kept as they are.
type AlarmHubStatusConnectorRelayValueNo string

const (
	AlarmHubStatusConnectorRelayValueNoConnected    AlarmHubStatusConnectorRelayValueNo = "connected"
	AlarmHubStatusConnectorRelayValueNoDisconnected AlarmHubStatusConnectorRelayValueNo = "disconnected"
)

// AlarmHubStatusConnectorTbValue is an API object.
type AlarmHubStatusConnectorTbValue struct {
	Plus  AlarmHubStatusConnectorTbValuePlus  `json:"+"`
	Minus AlarmHubStatusConnectorTbValueMinus `json:"-"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusConnectorTbValue) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusConnectorTbValue
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusConnectorTbValue) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusConnectorTbValue
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusConnectorTbValueMinus lists the known values. Newer values are kept as they are.
type AlarmHubStatusConnectorTbValueMinus string

const (
	AlarmHubStatusConnectorTbValueMinusConnected    AlarmHubStatusConnectorTbValueMinus = "connected"
	AlarmHubStatusConnectorTbValueMinusDisconnected AlarmHubStatusConnectorTbValueMinus = "disconnected"
)

// AlarmHubStatusConnectorTbValuePlus lists the known values. Newer values are kept as they are.
type AlarmHubStatusConnectorTbValuePlus string

const (
	AlarmHubStatusConnectorTbValuePlusConnected    AlarmHubStatusConnectorTbValuePlus = "connected"
	AlarmHubStatusConnectorTbValuePlusDisconnected AlarmHubStatusConnectorTbValuePlus = "disconnected"
)

// AlarmHubStatusCover is an API object.
type AlarmHubStatusCover struct {
	Distance *int64                     `json:"distance,omitzero"`
	Status   *AlarmHubStatusCoverStatus `json:"status,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusCover) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusCover
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusCover) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusCover
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusCoverStatus lists the known values. Newer values are kept as they are.
type AlarmHubStatusCoverStatus string

const (
	AlarmHubStatusCoverStatusOpen  AlarmHubStatusCoverStatus = "open"
	AlarmHubStatusCoverStatusClose AlarmHubStatusCoverStatus = "close"
)

// AlarmHubStatusCurrentMeterChannelStatusValue is an API object.
type AlarmHubStatusCurrentMeterChannelStatusValue struct {
	CriticalAlarm     AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarm `json:"criticalAlarm"`
	CriticalThreshold float64                                                   `json:"criticalThreshold"`
	Value             float64                                                   `json:"value"`
	WarningAlarm      AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarm  `json:"warningAlarm"`
	WarningThreshold  float64                                                   `json:"warningThreshold"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusCurrentMeterChannelStatusValue) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusCurrentMeterChannelStatusValue
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusCurrentMeterChannelStatusValue) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusCurrentMeterChannelStatusValue
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarm lists the known values. Newer values are kept as they are.
type AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarm string

const (
	AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarmNormal AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarm = "normal"
	AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarmAlert  AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarm = "alert"
)

// AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarm lists the known values. Newer values are kept as they are.
type AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarm string

const (
	AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarmNormal AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarm = "normal"
	AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarmAlert  AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarm = "alert"
)

// AlarmHubStatusCurrentMeterStatusValue is an API object.
type AlarmHubStatusCurrentMeterStatusValue struct {
	Critical      AlarmHubStatusCurrentMeterStatusValueCritical      `json:"critical"`
	Efuse         AlarmHubStatusCurrentMeterStatusValueEfuse         `json:"efuse"`
	Enable        AlarmHubStatusCurrentMeterStatusValueEnable        `json:"enable"`
	PowerValid    AlarmHubStatusCurrentMeterStatusValuePowerValid    `json:"powerValid"`
	TimingControl AlarmHubStatusCurrentMeterStatusValueTimingControl `json:"timingControl"`
	Warning       AlarmHubStatusCurrentMeterStatusValueWarning       `json:"warning"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusCurrentMeterStatusValue) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusCurrentMeterStatusValue
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusCurrentMeterStatusValue) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusCurrentMeterStatusValue
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusCurrentMeterStatusValueCritical lists the known values. Newer values are kept as they are.
type AlarmHubStatusCurrentMeterStatusValueCritical string

const (
	AlarmHubStatusCurrentMeterStatusValueCriticalNormal AlarmHubStatusCurrentMeterStatusValueCritical = "normal"
	AlarmHubStatusCurrentMeterStatusValueCriticalAlert  AlarmHubStatusCurrentMeterStatusValueCritical = "alert"
)

// AlarmHubStatusCurrentMeterStatusValueEfuse lists the known values. Newer values are kept as they are.
type AlarmHubStatusCurrentMeterStatusValueEfuse string

const (
	AlarmHubStatusCurrentMeterStatusValueEfuseNormal  AlarmHubStatusCurrentMeterStatusValueEfuse = "normal"
	AlarmHubStatusCurrentMeterStatusValueEfuseWarning AlarmHubStatusCurrentMeterStatusValueEfuse = "warning"
	AlarmHubStatusCurrentMeterStatusValueEfuseFault   AlarmHubStatusCurrentMeterStatusValueEfuse = "fault"
)

// AlarmHubStatusCurrentMeterStatusValueEnable lists the known values. Newer values are kept as they are.
type AlarmHubStatusCurrentMeterStatusValueEnable string

const (
	AlarmHubStatusCurrentMeterStatusValueEnableOn  AlarmHubStatusCurrentMeterStatusValueEnable = "on"
	AlarmHubStatusCurrentMeterStatusValueEnableOff AlarmHubStatusCurrentMeterStatusValueEnable = "off"
)

// AlarmHubStatusCurrentMeterStatusValuePowerValid lists the known values. Newer values are kept as they are.
type AlarmHubStatusCurrentMeterStatusValuePowerValid string

const (
	AlarmHubStatusCurrentMeterStatusValuePowerValidNormal AlarmHubStatusCurrentMeterStatusValuePowerValid = "normal"
	AlarmHubStatusCurrentMeterStatusValuePowerValidAlert  AlarmHubStatusCurrentMeterStatusValuePowerValid = "alert"
)

// AlarmHubStatusCurrentMeterStatusValueTimingControl lists the known values. Newer values are kept as they are.
type AlarmHubStatusCurrentMeterStatusValueTimingControl string

const (
	AlarmHubStatusCurrentMeterStatusValueTimingControlNormal AlarmHubStatusCurrentMeterStatusValueTimingControl = "normal"
	AlarmHubStatusCurrentMeterStatusValueTimingControlAlert  AlarmHubStatusCurrentMeterStatusValueTimingControl = "alert"
)

// AlarmHubStatusCurrentMeterStatusValueWarning lists the known values. Newer values are kept as they are.
type AlarmHubStatusCurrentMeterStatusValueWarning string

const (
	AlarmHubStatusCurrentMeterStatusValueWarningNormal AlarmHubStatusCurrentMeterStatusValueWarning = "normal"
	AlarmHubStatusCurrentMeterStatusValueWarningAlert  AlarmHubStatusCurrentMeterStatusValueWarning = "alert"
)

// AlarmHubStatusDeviceTamperStatus lists the known values. Newer values are kept as they are.
type AlarmHubStatusDeviceTamperStatus string

const (
	AlarmHubStatusDeviceTamperStatusTampered AlarmHubStatusDeviceTamperStatus = "tampered"
	AlarmHubStatusDeviceTamperStatusRestored AlarmHubStatusDeviceTamperStatus = "restored"
)

// AlarmHubStatusEmergencyTerminalStatus is an API object.
type AlarmHubStatusEmergencyTerminalStatus struct {
	IdleSubState   *AlarmHubStatusEmergencyTerminalStatusIdleSubState  `json:"idleSubState,omitzero"`
	MinusPinStatus AlarmHubStatusEmergencyTerminalStatusMinusPinStatus `json:"minusPinStatus"`
	PlusPinStatus  AlarmHubStatusEmergencyTerminalStatusPlusPinStatus  `json:"plusPinStatus"`
	TerminalStatus AlarmHubStatusEmergencyTerminalStatusTerminalStatus `json:"terminalStatus"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusEmergencyTerminalStatus) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusEmergencyTerminalStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusEmergencyTerminalStatus) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusEmergencyTerminalStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusEmergencyTerminalStatusIdleSubState lists the known values. Newer values are kept as they are.
type AlarmHubStatusEmergencyTerminalStatusIdleSubState string

const (
	AlarmHubStatusEmergencyTerminalStatusIdleSubStateOpen   AlarmHubStatusEmergencyTerminalStatusIdleSubState = "open"
	AlarmHubStatusEmergencyTerminalStatusIdleSubStateClosed AlarmHubStatusEmergencyTerminalStatusIdleSubState = "closed"
)

// AlarmHubStatusEmergencyTerminalStatusMinusPinStatus lists the known values. Newer values are kept as they are.
type AlarmHubStatusEmergencyTerminalStatusMinusPinStatus string

const (
	AlarmHubStatusEmergencyTerminalStatusMinusPinStatusDisabled     AlarmHubStatusEmergencyTerminalStatusMinusPinStatus = "disabled"
	AlarmHubStatusEmergencyTerminalStatusMinusPinStatusIdle         AlarmHubStatusEmergencyTerminalStatusMinusPinStatus = "idle"
	AlarmHubStatusEmergencyTerminalStatusMinusPinStatusNotConnected AlarmHubStatusEmergencyTerminalStatusMinusPinStatus = "not-connected"
	AlarmHubStatusEmergencyTerminalStatusMinusPinStatusTamper       AlarmHubStatusEmergencyTerminalStatusMinusPinStatus = "tamper"
	AlarmHubStatusEmergencyTerminalStatusMinusPinStatusTriggered    AlarmHubStatusEmergencyTerminalStatusMinusPinStatus = "triggered"
	AlarmHubStatusEmergencyTerminalStatusMinusPinStatusCut          AlarmHubStatusEmergencyTerminalStatusMinusPinStatus = "cut"
	AlarmHubStatusEmergencyTerminalStatusMinusPinStatusShort        AlarmHubStatusEmergencyTerminalStatusMinusPinStatus = "short"
)

// AlarmHubStatusEmergencyTerminalStatusPlusPinStatus lists the known values. Newer values are kept as they are.
type AlarmHubStatusEmergencyTerminalStatusPlusPinStatus string

const (
	AlarmHubStatusEmergencyTerminalStatusPlusPinStatusDisabled     AlarmHubStatusEmergencyTerminalStatusPlusPinStatus = "disabled"
	AlarmHubStatusEmergencyTerminalStatusPlusPinStatusIdle         AlarmHubStatusEmergencyTerminalStatusPlusPinStatus = "idle"
	AlarmHubStatusEmergencyTerminalStatusPlusPinStatusNotConnected AlarmHubStatusEmergencyTerminalStatusPlusPinStatus = "not-connected"
	AlarmHubStatusEmergencyTerminalStatusPlusPinStatusTamper       AlarmHubStatusEmergencyTerminalStatusPlusPinStatus = "tamper"
	AlarmHubStatusEmergencyTerminalStatusPlusPinStatusTriggered    AlarmHubStatusEmergencyTerminalStatusPlusPinStatus = "triggered"
	AlarmHubStatusEmergencyTerminalStatusPlusPinStatusCut          AlarmHubStatusEmergencyTerminalStatusPlusPinStatus = "cut"
	AlarmHubStatusEmergencyTerminalStatusPlusPinStatusShort        AlarmHubStatusEmergencyTerminalStatusPlusPinStatus = "short"
)

// AlarmHubStatusEmergencyTerminalStatusTerminalStatus lists the known values. Newer values are kept as they are.
type AlarmHubStatusEmergencyTerminalStatusTerminalStatus string

const (
	AlarmHubStatusEmergencyTerminalStatusTerminalStatusDisabled           AlarmHubStatusEmergencyTerminalStatusTerminalStatus = "disabled"
	AlarmHubStatusEmergencyTerminalStatusTerminalStatusIdle               AlarmHubStatusEmergencyTerminalStatusTerminalStatus = "idle"
	AlarmHubStatusEmergencyTerminalStatusTerminalStatusNotConnected       AlarmHubStatusEmergencyTerminalStatusTerminalStatus = "not-connected"
	AlarmHubStatusEmergencyTerminalStatusTerminalStatusTamper             AlarmHubStatusEmergencyTerminalStatusTerminalStatus = "tamper"
	AlarmHubStatusEmergencyTerminalStatusTerminalStatusTriggered          AlarmHubStatusEmergencyTerminalStatusTerminalStatus = "triggered"
	AlarmHubStatusEmergencyTerminalStatusTerminalStatusCut                AlarmHubStatusEmergencyTerminalStatusTerminalStatus = "cut"
	AlarmHubStatusEmergencyTerminalStatusTerminalStatusShort              AlarmHubStatusEmergencyTerminalStatusTerminalStatus = "short"
	AlarmHubStatusEmergencyTerminalStatusTerminalStatusPartiallyConnected AlarmHubStatusEmergencyTerminalStatusTerminalStatus = "partially-connected"
)

// AlarmHubStatusInputPower is an API object.
type AlarmHubStatusInputPower struct {
	Bt   *AlarmHubStatusInputPowerBt   `json:"bt,omitzero"`
	Typ1 *AlarmHubStatusInputPowerTyp1 `json:"typ1,omitzero"`
	Typ2 *AlarmHubStatusInputPowerTyp2 `json:"typ2,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusInputPower) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusInputPower
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusInputPower) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusInputPower
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusInputPowerBt lists the known values. Newer values are kept as they are.
type AlarmHubStatusInputPowerBt string

const (
	AlarmHubStatusInputPowerBtLow  AlarmHubStatusInputPowerBt = "low"
	AlarmHubStatusInputPowerBtHigh AlarmHubStatusInputPowerBt = "high"
)

// AlarmHubStatusInputPowerTyp1 lists the known values. Newer values are kept as they are.
type AlarmHubStatusInputPowerTyp1 string

const (
	AlarmHubStatusInputPowerTyp1Low  AlarmHubStatusInputPowerTyp1 = "low"
	AlarmHubStatusInputPowerTyp1High AlarmHubStatusInputPowerTyp1 = "high"
)

// AlarmHubStatusInputPowerTyp2 lists the known values. Newer values are kept as they are.
type AlarmHubStatusInputPowerTyp2 string

const (
	AlarmHubStatusInputPowerTyp2Low  AlarmHubStatusInputPowerTyp2 = "low"
	AlarmHubStatusInputPowerTyp2High AlarmHubStatusInputPowerTyp2 = "high"
)

// AlarmHubStatusInputTerminalStatusValue is an API object.
type AlarmHubStatusInputTerminalStatusValue struct {
	IdleSubState   *AlarmHubStatusInputTerminalStatusValueIdleSubState  `json:"idleSubState,omitzero"`
	MinusPinStatus AlarmHubStatusInputTerminalStatusValueMinusPinStatus `json:"minusPinStatus"`
	PlusPinStatus  AlarmHubStatusInputTerminalStatusValuePlusPinStatus  `json:"plusPinStatus"`
	TerminalStatus AlarmHubStatusInputTerminalStatusValueTerminalStatus `json:"terminalStatus"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusInputTerminalStatusValue) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusInputTerminalStatusValue
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusInputTerminalStatusValue) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusInputTerminalStatusValue
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusInputTerminalStatusValueIdleSubState lists the known values. Newer values are kept as they are.
type AlarmHubStatusInputTerminalStatusValueIdleSubState string

const (
	AlarmHubStatusInputTerminalStatusValueIdleSubStateOpen   AlarmHubStatusInputTerminalStatusValueIdleSubState = "open"
	AlarmHubStatusInputTerminalStatusValueIdleSubStateClosed AlarmHubStatusInputTerminalStatusValueIdleSubState = "closed"
)

// AlarmHubStatusInputTerminalStatusValueMinusPinStatus lists the known values. Newer values are kept as they are.
type AlarmHubStatusInputTerminalStatusValueMinusPinStatus string

const (
	AlarmHubStatusInputTerminalStatusValueMinusPinStatusDisabled     AlarmHubStatusInputTerminalStatusValueMinusPinStatus = "disabled"
	AlarmHubStatusInputTerminalStatusValueMinusPinStatusIdle         AlarmHubStatusInputTerminalStatusValueMinusPinStatus = "idle"
	AlarmHubStatusInputTerminalStatusValueMinusPinStatusNotConnected AlarmHubStatusInputTerminalStatusValueMinusPinStatus = "not-connected"
	AlarmHubStatusInputTerminalStatusValueMinusPinStatusTamper       AlarmHubStatusInputTerminalStatusValueMinusPinStatus = "tamper"
	AlarmHubStatusInputTerminalStatusValueMinusPinStatusTriggered    AlarmHubStatusInputTerminalStatusValueMinusPinStatus = "triggered"
	AlarmHubStatusInputTerminalStatusValueMinusPinStatusCut          AlarmHubStatusInputTerminalStatusValueMinusPinStatus = "cut"
	AlarmHubStatusInputTerminalStatusValueMinusPinStatusShort        AlarmHubStatusInputTerminalStatusValueMinusPinStatus = "short"
)

// AlarmHubStatusInputTerminalStatusValuePlusPinStatus lists the known values. Newer values are kept as they are.
type AlarmHubStatusInputTerminalStatusValuePlusPinStatus string

const (
	AlarmHubStatusInputTerminalStatusValuePlusPinStatusDisabled     AlarmHubStatusInputTerminalStatusValuePlusPinStatus = "disabled"
	AlarmHubStatusInputTerminalStatusValuePlusPinStatusIdle         AlarmHubStatusInputTerminalStatusValuePlusPinStatus = "idle"
	AlarmHubStatusInputTerminalStatusValuePlusPinStatusNotConnected AlarmHubStatusInputTerminalStatusValuePlusPinStatus = "not-connected"
	AlarmHubStatusInputTerminalStatusValuePlusPinStatusTamper       AlarmHubStatusInputTerminalStatusValuePlusPinStatus = "tamper"
	AlarmHubStatusInputTerminalStatusValuePlusPinStatusTriggered    AlarmHubStatusInputTerminalStatusValuePlusPinStatus = "triggered"
	AlarmHubStatusInputTerminalStatusValuePlusPinStatusCut          AlarmHubStatusInputTerminalStatusValuePlusPinStatus = "cut"
	AlarmHubStatusInputTerminalStatusValuePlusPinStatusShort        AlarmHubStatusInputTerminalStatusValuePlusPinStatus = "short"
)

// AlarmHubStatusInputTerminalStatusValueTerminalStatus lists the known values. Newer values are kept as they are.
type AlarmHubStatusInputTerminalStatusValueTerminalStatus string

const (
	AlarmHubStatusInputTerminalStatusValueTerminalStatusDisabled           AlarmHubStatusInputTerminalStatusValueTerminalStatus = "disabled"
	AlarmHubStatusInputTerminalStatusValueTerminalStatusIdle               AlarmHubStatusInputTerminalStatusValueTerminalStatus = "idle"
	AlarmHubStatusInputTerminalStatusValueTerminalStatusNotConnected       AlarmHubStatusInputTerminalStatusValueTerminalStatus = "not-connected"
	AlarmHubStatusInputTerminalStatusValueTerminalStatusTamper             AlarmHubStatusInputTerminalStatusValueTerminalStatus = "tamper"
	AlarmHubStatusInputTerminalStatusValueTerminalStatusTriggered          AlarmHubStatusInputTerminalStatusValueTerminalStatus = "triggered"
	AlarmHubStatusInputTerminalStatusValueTerminalStatusCut                AlarmHubStatusInputTerminalStatusValueTerminalStatus = "cut"
	AlarmHubStatusInputTerminalStatusValueTerminalStatusShort              AlarmHubStatusInputTerminalStatusValueTerminalStatus = "short"
	AlarmHubStatusInputTerminalStatusValueTerminalStatusPartiallyConnected AlarmHubStatusInputTerminalStatusValueTerminalStatus = "partially-connected"
)

// AlarmHubStatusInputValue is an API object.
type AlarmHubStatusInputValue struct {
	AllowedArmingProfiles         []string                                               `json:"allowedArmingProfiles,omitzero"`
	CameraID                      *string                                                `json:"cameraId,omitzero"`
	Enable                        AlarmHubStatusInputValueEnable                         `json:"enable"`
	Eolr                          int64                                                  `json:"eolr"`
	InputType                     *AlarmHubStatusInputValueInputType                     `json:"inputType,omitzero"`
	LastTriggeredAt               *float64                                               `json:"lastTriggeredAt,omitzero"`
	Name                          *string                                                `json:"name,omitzero"`
	PowerReset                    *bool                                                  `json:"powerReset,omitzero"`
	Resistor                      float64                                                `json:"resistor"`
	Status                        AlarmHubStatusInputValueStatus                         `json:"status"`
	Trigger                       int64                                                  `json:"trigger"`
	TriggerOnCurrentArmingProfile *AlarmHubStatusInputValueTriggerOnCurrentArmingProfile `json:"triggerOnCurrentArmingProfile,omitzero"`
	TriggerWhenDisarmed           *AlarmHubStatusInputValueTriggerWhenDisarmed           `json:"triggerWhenDisarmed,omitzero"`
	Type                          string                                                 `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusInputValue) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusInputValue
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusInputValue) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusInputValue
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusInputValueEnable lists the known values. Newer values are kept as they are.
type AlarmHubStatusInputValueEnable string

const (
	AlarmHubStatusInputValueEnableOn  AlarmHubStatusInputValueEnable = "on"
	AlarmHubStatusInputValueEnableOff AlarmHubStatusInputValueEnable = "off"
)

// AlarmHubStatusInputValueInputType lists the known values. Newer values are kept as they are.
type AlarmHubStatusInputValueInputType string

const (
	AlarmHubStatusInputValueInputTypeMotion          AlarmHubStatusInputValueInputType = "MOTION"
	AlarmHubStatusInputValueInputTypeEntry           AlarmHubStatusInputValueInputType = "ENTRY"
	AlarmHubStatusInputValueInputTypeSmoke           AlarmHubStatusInputValueInputType = "SMOKE"
	AlarmHubStatusInputValueInputTypeGlassBreak      AlarmHubStatusInputValueInputType = "GLASS_BREAK"
	AlarmHubStatusInputValueInputTypeEmergencyButton AlarmHubStatusInputValueInputType = "EMERGENCY_BUTTON"
)

// AlarmHubStatusInputValueStatus lists the known values. Newer values are kept as they are.
type AlarmHubStatusInputValueStatus string

const (
	AlarmHubStatusInputValueStatusNormal AlarmHubStatusInputValueStatus = "normal"
	AlarmHubStatusInputValueStatusAlarm  AlarmHubStatusInputValueStatus = "alarm"
	AlarmHubStatusInputValueStatusFault  AlarmHubStatusInputValueStatus = "fault"
	AlarmHubStatusInputValueStatusShort  AlarmHubStatusInputValueStatus = "short"
	AlarmHubStatusInputValueStatusCut    AlarmHubStatusInputValueStatus = "cut"
)

// AlarmHubStatusInputValueTriggerOnCurrentArmingProfile lists the known values. Newer values are kept as they are.
type AlarmHubStatusInputValueTriggerOnCurrentArmingProfile string

const (
	AlarmHubStatusInputValueTriggerOnCurrentArmingProfileOn  AlarmHubStatusInputValueTriggerOnCurrentArmingProfile = "on"
	AlarmHubStatusInputValueTriggerOnCurrentArmingProfileOff AlarmHubStatusInputValueTriggerOnCurrentArmingProfile = "off"
)

// AlarmHubStatusInputValueTriggerWhenDisarmed lists the known values. Newer values are kept as they are.
type AlarmHubStatusInputValueTriggerWhenDisarmed string

const (
	AlarmHubStatusInputValueTriggerWhenDisarmedOn  AlarmHubStatusInputValueTriggerWhenDisarmed = "on"
	AlarmHubStatusInputValueTriggerWhenDisarmedOff AlarmHubStatusInputValueTriggerWhenDisarmed = "off"
)

// AlarmHubStatusOutputTerminalStatusValue is an API object.
type AlarmHubStatusOutputTerminalStatusValue struct {
	EfuseAlert  AlarmHubStatusOutputTerminalStatusValueEfuseAlert  `json:"efuseAlert"`
	Mode        AlarmHubStatusOutputTerminalStatusValueMode        `json:"mode"`
	Pins        AlarmHubStatusOutputTerminalStatusValuePins        `json:"pins"`
	StatusLabel AlarmHubStatusOutputTerminalStatusValueStatusLabel `json:"statusLabel"`
	WiredPins   []AlarmHubStatusOutputTerminalStatusValueWiredPin  `json:"wiredPins"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusOutputTerminalStatusValue) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusOutputTerminalStatusValue
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusOutputTerminalStatusValue) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusOutputTerminalStatusValue
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusOutputTerminalStatusValueEfuseAlert lists the known values. Newer values are kept as they are.
type AlarmHubStatusOutputTerminalStatusValueEfuseAlert string

const (
	AlarmHubStatusOutputTerminalStatusValueEfuseAlertNone        AlarmHubStatusOutputTerminalStatusValueEfuseAlert = "none"
	AlarmHubStatusOutputTerminalStatusValueEfuseAlertHighCurrent AlarmHubStatusOutputTerminalStatusValueEfuseAlert = "high-current"
	AlarmHubStatusOutputTerminalStatusValueEfuseAlertOverCurrent AlarmHubStatusOutputTerminalStatusValueEfuseAlert = "over-current"
)

// AlarmHubStatusOutputTerminalStatusValueMode lists the known values. Newer values are kept as they are.
type AlarmHubStatusOutputTerminalStatusValueMode string

const (
	AlarmHubStatusOutputTerminalStatusValueModeDryContact AlarmHubStatusOutputTerminalStatusValueMode = "dry-contact"
	AlarmHubStatusOutputTerminalStatusValueModePowered12v AlarmHubStatusOutputTerminalStatusValueMode = "powered-12v"
)

// AlarmHubStatusOutputTerminalStatusValuePins is an API object.
type AlarmHubStatusOutputTerminalStatusValuePins struct {
	Com AlarmHubStatusOutputTerminalStatusValuePinsCom `json:"com"`
	Nc  AlarmHubStatusOutputTerminalStatusValuePinsNc  `json:"nc"`
	No  AlarmHubStatusOutputTerminalStatusValuePinsNo  `json:"no"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusOutputTerminalStatusValuePins) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusOutputTerminalStatusValuePins
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusOutputTerminalStatusValuePins) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusOutputTerminalStatusValuePins
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusOutputTerminalStatusValuePinsCom lists the known values. Newer values are kept as they are.
type AlarmHubStatusOutputTerminalStatusValuePinsCom string

const (
	AlarmHubStatusOutputTerminalStatusValuePinsComDisabled     AlarmHubStatusOutputTerminalStatusValuePinsCom = "disabled"
	AlarmHubStatusOutputTerminalStatusValuePinsComIdle         AlarmHubStatusOutputTerminalStatusValuePinsCom = "idle"
	AlarmHubStatusOutputTerminalStatusValuePinsComNotConnected AlarmHubStatusOutputTerminalStatusValuePinsCom = "not-connected"
	AlarmHubStatusOutputTerminalStatusValuePinsComTamper       AlarmHubStatusOutputTerminalStatusValuePinsCom = "tamper"
	AlarmHubStatusOutputTerminalStatusValuePinsComTriggered    AlarmHubStatusOutputTerminalStatusValuePinsCom = "triggered"
	AlarmHubStatusOutputTerminalStatusValuePinsComCut          AlarmHubStatusOutputTerminalStatusValuePinsCom = "cut"
	AlarmHubStatusOutputTerminalStatusValuePinsComShort        AlarmHubStatusOutputTerminalStatusValuePinsCom = "short"
)

// AlarmHubStatusOutputTerminalStatusValuePinsNc lists the known values. Newer values are kept as they are.
type AlarmHubStatusOutputTerminalStatusValuePinsNc string

const (
	AlarmHubStatusOutputTerminalStatusValuePinsNcDisabled     AlarmHubStatusOutputTerminalStatusValuePinsNc = "disabled"
	AlarmHubStatusOutputTerminalStatusValuePinsNcIdle         AlarmHubStatusOutputTerminalStatusValuePinsNc = "idle"
	AlarmHubStatusOutputTerminalStatusValuePinsNcNotConnected AlarmHubStatusOutputTerminalStatusValuePinsNc = "not-connected"
	AlarmHubStatusOutputTerminalStatusValuePinsNcTamper       AlarmHubStatusOutputTerminalStatusValuePinsNc = "tamper"
	AlarmHubStatusOutputTerminalStatusValuePinsNcTriggered    AlarmHubStatusOutputTerminalStatusValuePinsNc = "triggered"
	AlarmHubStatusOutputTerminalStatusValuePinsNcCut          AlarmHubStatusOutputTerminalStatusValuePinsNc = "cut"
	AlarmHubStatusOutputTerminalStatusValuePinsNcShort        AlarmHubStatusOutputTerminalStatusValuePinsNc = "short"
)

// AlarmHubStatusOutputTerminalStatusValuePinsNo lists the known values. Newer values are kept as they are.
type AlarmHubStatusOutputTerminalStatusValuePinsNo string

const (
	AlarmHubStatusOutputTerminalStatusValuePinsNoDisabled     AlarmHubStatusOutputTerminalStatusValuePinsNo = "disabled"
	AlarmHubStatusOutputTerminalStatusValuePinsNoIdle         AlarmHubStatusOutputTerminalStatusValuePinsNo = "idle"
	AlarmHubStatusOutputTerminalStatusValuePinsNoNotConnected AlarmHubStatusOutputTerminalStatusValuePinsNo = "not-connected"
	AlarmHubStatusOutputTerminalStatusValuePinsNoTamper       AlarmHubStatusOutputTerminalStatusValuePinsNo = "tamper"
	AlarmHubStatusOutputTerminalStatusValuePinsNoTriggered    AlarmHubStatusOutputTerminalStatusValuePinsNo = "triggered"
	AlarmHubStatusOutputTerminalStatusValuePinsNoCut          AlarmHubStatusOutputTerminalStatusValuePinsNo = "cut"
	AlarmHubStatusOutputTerminalStatusValuePinsNoShort        AlarmHubStatusOutputTerminalStatusValuePinsNo = "short"
)

// AlarmHubStatusOutputTerminalStatusValueStatusLabel lists the known values. Newer values are kept as they are.
type AlarmHubStatusOutputTerminalStatusValueStatusLabel string

const (
	AlarmHubStatusOutputTerminalStatusValueStatusLabelDisabled AlarmHubStatusOutputTerminalStatusValueStatusLabel = "disabled"
	AlarmHubStatusOutputTerminalStatusValueStatusLabelOff      AlarmHubStatusOutputTerminalStatusValueStatusLabel = "off"
	AlarmHubStatusOutputTerminalStatusValueStatusLabelActive   AlarmHubStatusOutputTerminalStatusValueStatusLabel = "active"
)

// AlarmHubStatusOutputTerminalStatusValueWiredPin lists the known values. Newer values are kept as they are.
type AlarmHubStatusOutputTerminalStatusValueWiredPin string

const (
	AlarmHubStatusOutputTerminalStatusValueWiredPinPlus  AlarmHubStatusOutputTerminalStatusValueWiredPin = "+"
	AlarmHubStatusOutputTerminalStatusValueWiredPinMinus AlarmHubStatusOutputTerminalStatusValueWiredPin = "-"
	AlarmHubStatusOutputTerminalStatusValueWiredPinNc    AlarmHubStatusOutputTerminalStatusValueWiredPin = "nc"
	AlarmHubStatusOutputTerminalStatusValueWiredPinNo    AlarmHubStatusOutputTerminalStatusValueWiredPin = "no"
	AlarmHubStatusOutputTerminalStatusValueWiredPinCom   AlarmHubStatusOutputTerminalStatusValueWiredPin = "com"
)

// AlarmHubStatusOutputValue is an API object.
type AlarmHubStatusOutputValue struct {
	Active   AlarmHubStatusOutputValueActive `json:"active"`
	Delay    *int64                          `json:"delay,omitzero"`
	Duration *int64                          `json:"duration,omitzero"`
	Enable   AlarmHubStatusOutputValueEnable `json:"enable"`
	Name     *string                         `json:"name,omitzero"`
	Status   AlarmHubStatusOutputValueStatus `json:"status"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusOutputValue) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusOutputValue
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusOutputValue) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusOutputValue
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusOutputValueActive lists the known values. Newer values are kept as they are.
type AlarmHubStatusOutputValueActive string

const (
	AlarmHubStatusOutputValueActiveOn  AlarmHubStatusOutputValueActive = "on"
	AlarmHubStatusOutputValueActiveOff AlarmHubStatusOutputValueActive = "off"
)

// AlarmHubStatusOutputValueEnable lists the known values. Newer values are kept as they are.
type AlarmHubStatusOutputValueEnable string

const (
	AlarmHubStatusOutputValueEnableOn  AlarmHubStatusOutputValueEnable = "on"
	AlarmHubStatusOutputValueEnableOff AlarmHubStatusOutputValueEnable = "off"
)

// AlarmHubStatusOutputValueStatus lists the known values. Newer values are kept as they are.
type AlarmHubStatusOutputValueStatus string

const (
	AlarmHubStatusOutputValueStatusWet AlarmHubStatusOutputValueStatus = "wet"
	AlarmHubStatusOutputValueStatusDry AlarmHubStatusOutputValueStatus = "dry"
)

// AlarmHubStatusPoeout is an API object.
type AlarmHubStatusPoeout struct {
	Connection  *AlarmHubStatusPoeoutConnection  `json:"connection,omitzero"`
	PowerSupply *AlarmHubStatusPoeoutPowerSupply `json:"powerSupply,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusPoeout) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusPoeout
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusPoeout) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusPoeout
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusPoeoutConnection lists the known values. Newer values are kept as they are.
type AlarmHubStatusPoeoutConnection string

const (
	AlarmHubStatusPoeoutConnectionConnected    AlarmHubStatusPoeoutConnection = "connected"
	AlarmHubStatusPoeoutConnectionDisconnected AlarmHubStatusPoeoutConnection = "disconnected"
)

// AlarmHubStatusPoeoutPowerSupply lists the known values. Newer values are kept as they are.
type AlarmHubStatusPoeoutPowerSupply string

const (
	AlarmHubStatusPoeoutPowerSupplyOn  AlarmHubStatusPoeoutPowerSupply = "on"
	AlarmHubStatusPoeoutPowerSupplyOff AlarmHubStatusPoeoutPowerSupply = "off"
)

// AlarmHubStatusPowerMeterValue is an API object.
type AlarmHubStatusPowerMeterValue struct {
	Alarm          AlarmHubStatusPowerMeterValueAlarm  `json:"alarm"`
	Current        float64                             `json:"current"`
	Efuse          AlarmHubStatusPowerMeterValueEfuse  `json:"efuse"`
	Enable         AlarmHubStatusPowerMeterValueEnable `json:"enable"`
	Power          float64                             `json:"power"`
	PowerThreshold float64                             `json:"powerThreshold"`
	Voltage        float64                             `json:"voltage"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubStatusPowerMeterValue) UnmarshalJSON(data []byte) error {
	type plain AlarmHubStatusPowerMeterValue
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubStatusPowerMeterValue) MarshalJSON() ([]byte, error) {
	type plain AlarmHubStatusPowerMeterValue
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubStatusPowerMeterValueAlarm lists the known values. Newer values are kept as they are.
type AlarmHubStatusPowerMeterValueAlarm string

const (
	AlarmHubStatusPowerMeterValueAlarmNormal AlarmHubStatusPowerMeterValueAlarm = "normal"
	AlarmHubStatusPowerMeterValueAlarmAlert  AlarmHubStatusPowerMeterValueAlarm = "alert"
)

// AlarmHubStatusPowerMeterValueEfuse lists the known values. Newer values are kept as they are.
type AlarmHubStatusPowerMeterValueEfuse string

const (
	AlarmHubStatusPowerMeterValueEfuseNormal  AlarmHubStatusPowerMeterValueEfuse = "normal"
	AlarmHubStatusPowerMeterValueEfuseWarning AlarmHubStatusPowerMeterValueEfuse = "warning"
	AlarmHubStatusPowerMeterValueEfuseFault   AlarmHubStatusPowerMeterValueEfuse = "fault"
)

// AlarmHubStatusPowerMeterValueEnable lists the known values. Newer values are kept as they are.
type AlarmHubStatusPowerMeterValueEnable string

const (
	AlarmHubStatusPowerMeterValueEnableOn  AlarmHubStatusPowerMeterValueEnable = "on"
	AlarmHubStatusPowerMeterValueEnableOff AlarmHubStatusPowerMeterValueEnable = "off"
)

// AlarmHubTamperEvent is an API object.
type AlarmHubTamperEvent struct {
	Device   string                       `json:"device"`
	End      *float64                     `json:"end,omitzero"`
	ID       string                       `json:"id"`
	Metadata *AlarmHubTamperEventMetadata `json:"metadata,omitzero"`
	ModelKey string                       `json:"modelKey"`
	Start    float64                      `json:"start"`
	Type     string                       `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubTamperEvent) UnmarshalJSON(data []byte) error {
	type plain AlarmHubTamperEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubTamperEvent) MarshalJSON() ([]byte, error) {
	type plain AlarmHubTamperEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "alarmHubTamper"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubTamperEventMetadata is an API object.
type AlarmHubTamperEventMetadata struct {
	AlarmType  AlarmHubTamperEventMetadataAlarmType  `json:"alarmType"`
	DeviceID   AlarmHubTamperEventMetadataDeviceID   `json:"deviceId"`
	DeviceName AlarmHubTamperEventMetadataDeviceName `json:"deviceName"`
	Pin        AlarmHubTamperEventMetadataPin        `json:"pin"`
	Status     AlarmHubTamperEventMetadataStatus     `json:"status"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubTamperEventMetadata) UnmarshalJSON(data []byte) error {
	type plain AlarmHubTamperEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubTamperEventMetadata) MarshalJSON() ([]byte, error) {
	type plain AlarmHubTamperEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubTamperEventMetadataAlarmType is an API object.
type AlarmHubTamperEventMetadataAlarmType struct {
	Text AlarmHubTamperEventMetadataAlarmTypeText `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubTamperEventMetadataAlarmType) UnmarshalJSON(data []byte) error {
	type plain AlarmHubTamperEventMetadataAlarmType
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubTamperEventMetadataAlarmType) MarshalJSON() ([]byte, error) {
	type plain AlarmHubTamperEventMetadataAlarmType
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubTamperEventMetadataAlarmTypeText lists the known values. Newer values are kept as they are.
type AlarmHubTamperEventMetadataAlarmTypeText string

const (
	AlarmHubTamperEventMetadataAlarmTypeTextSmoke             AlarmHubTamperEventMetadataAlarmTypeText = "smoke"
	AlarmHubTamperEventMetadataAlarmTypeTextCo                AlarmHubTamperEventMetadataAlarmTypeText = "CO"
	AlarmHubTamperEventMetadataAlarmTypeTextGlassBreak        AlarmHubTamperEventMetadataAlarmTypeText = "glassBreak"
	AlarmHubTamperEventMetadataAlarmTypeTextSensorButtonPress AlarmHubTamperEventMetadataAlarmTypeText = "sensorButtonPress"
	AlarmHubTamperEventMetadataAlarmTypeTextTamper            AlarmHubTamperEventMetadataAlarmTypeText = "tamper"
	AlarmHubTamperEventMetadataAlarmTypeTextShort             AlarmHubTamperEventMetadataAlarmTypeText = "short"
	AlarmHubTamperEventMetadataAlarmTypeTextCut               AlarmHubTamperEventMetadataAlarmTypeText = "cut"
)

// AlarmHubTamperEventMetadataDeviceID is an API object.
type AlarmHubTamperEventMetadataDeviceID struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubTamperEventMetadataDeviceID) UnmarshalJSON(data []byte) error {
	type plain AlarmHubTamperEventMetadataDeviceID
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubTamperEventMetadataDeviceID) MarshalJSON() ([]byte, error) {
	type plain AlarmHubTamperEventMetadataDeviceID
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubTamperEventMetadataDeviceName is an API object.
type AlarmHubTamperEventMetadataDeviceName struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubTamperEventMetadataDeviceName) UnmarshalJSON(data []byte) error {
	type plain AlarmHubTamperEventMetadataDeviceName
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubTamperEventMetadataDeviceName) MarshalJSON() ([]byte, error) {
	type plain AlarmHubTamperEventMetadataDeviceName
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubTamperEventMetadataPin is an API object.
type AlarmHubTamperEventMetadataPin struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubTamperEventMetadataPin) UnmarshalJSON(data []byte) error {
	type plain AlarmHubTamperEventMetadataPin
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubTamperEventMetadataPin) MarshalJSON() ([]byte, error) {
	type plain AlarmHubTamperEventMetadataPin
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubTamperEventMetadataStatus is an API object.
type AlarmHubTamperEventMetadataStatus struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubTamperEventMetadataStatus) UnmarshalJSON(data []byte) error {
	type plain AlarmHubTamperEventMetadataStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubTamperEventMetadataStatus) MarshalJSON() ([]byte, error) {
	type plain AlarmHubTamperEventMetadataStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubsPatchRequest is an API object.
type AlarmHubsPatchRequest struct {
	Name *string `json:"name,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubsPatchRequest) UnmarshalJSON(data []byte) error {
	type plain AlarmHubsPatchRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubsPatchRequest) MarshalJSON() ([]byte, error) {
	type plain AlarmHubsPatchRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmHubsTriggerOutputRequest is an API object.
type AlarmHubsTriggerOutputRequest struct {
	Delay    *int64 `json:"delay,omitzero"`
	Duration *int64 `json:"duration,omitzero"`
	Enable   *bool  `json:"enable,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmHubsTriggerOutputRequest) UnmarshalJSON(data []byte) error {
	type plain AlarmHubsTriggerOutputRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmHubsTriggerOutputRequest) MarshalJSON() ([]byte, error) {
	type plain AlarmHubsTriggerOutputRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// AlarmSettings is an API object.
type AlarmSettings struct {
	IsEnabled *bool `json:"isEnabled,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AlarmSettings) UnmarshalJSON(data []byte) error {
	type plain AlarmSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AlarmSettings) MarshalJSON() ([]byte, error) {
	type plain AlarmSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// ArmProfile is an API object.
type ArmProfile struct {
	ActivationDelay  float64       `json:"activationDelay"`
	Automations      []string      `json:"automations"`
	CreatedAt        float64       `json:"createdAt"`
	Creator          *string       `json:"creator,omitzero"`
	ID               string        `json:"id"`
	Name             string        `json:"name"`
	RecordEverything bool          `json:"recordEverything"`
	Schedules        []ArmSchedule `json:"schedules"`
	UpdatedAt        float64       `json:"updatedAt"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ArmProfile) UnmarshalJSON(data []byte) error {
	type plain ArmProfile
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ArmProfile) MarshalJSON() ([]byte, error) {
	type plain ArmProfile
	return core.EncodeObject(plain(m), m.Extra)
}

// ArmProfilesCreateRequest is an API object.
type ArmProfilesCreateRequest struct {
	ActivationDelay  float64       `json:"activationDelay"`
	Automations      []string      `json:"automations"`
	Name             string        `json:"name"`
	RecordEverything bool          `json:"recordEverything"`
	Schedules        []ArmSchedule `json:"schedules"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ArmProfilesCreateRequest) UnmarshalJSON(data []byte) error {
	type plain ArmProfilesCreateRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ArmProfilesCreateRequest) MarshalJSON() ([]byte, error) {
	type plain ArmProfilesCreateRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// ArmProfilesPatchRequest is an API object.
type ArmProfilesPatchRequest struct {
	ActivationDelay  *float64      `json:"activationDelay,omitzero"`
	Automations      []string      `json:"automations,omitzero"`
	Name             *string       `json:"name,omitzero"`
	RecordEverything *bool         `json:"recordEverything,omitzero"`
	Schedules        []ArmSchedule `json:"schedules,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ArmProfilesPatchRequest) UnmarshalJSON(data []byte) error {
	type plain ArmProfilesPatchRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ArmProfilesPatchRequest) MarshalJSON() ([]byte, error) {
	type plain ArmProfilesPatchRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// ArmProfilesPatchSettingsRequest is an API object.
type ArmProfilesPatchSettingsRequest struct {
	ArmProfileID string `json:"armProfileId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ArmProfilesPatchSettingsRequest) UnmarshalJSON(data []byte) error {
	type plain ArmProfilesPatchSettingsRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ArmProfilesPatchSettingsRequest) MarshalJSON() ([]byte, error) {
	type plain ArmProfilesPatchSettingsRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// ArmSchedule is an API object.
type ArmSchedule struct {
	End   string `json:"end"`
	Start string `json:"start"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ArmSchedule) UnmarshalJSON(data []byte) error {
	type plain ArmSchedule
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ArmSchedule) MarshalJSON() ([]byte, error) {
	type plain ArmSchedule
	return core.EncodeObject(plain(m), m.Extra)
}

// AssetFileType lists the known values. Newer values are kept as they are.
type AssetFileType string

const (
	AssetFileTypeAnimations AssetFileType = "animations"
)

// AudioType lists the known values. Newer values are kept as they are.
type AudioType string

const (
	AudioTypeAlrmSmoke      AudioType = "alrmSmoke"
	AudioTypeAlrmCmonx      AudioType = "alrmCmonx"
	AudioTypeAlrmSiren      AudioType = "alrmSiren"
	AudioTypeAlrmBabyCry    AudioType = "alrmBabyCry"
	AudioTypeAlrmSpeak      AudioType = "alrmSpeak"
	AudioTypeAlrmBark       AudioType = "alrmBark"
	AudioTypeAlrmBurglar    AudioType = "alrmBurglar"
	AudioTypeAlrmCarHorn    AudioType = "alrmCarHorn"
	AudioTypeAlrmGlassBreak AudioType = "alrmGlassBreak"
)

// BatteryStatus is an API object.
type BatteryStatus struct {
	IsLow      *bool    `json:"isLow,omitzero"`
	Percentage *float64 `json:"percentage,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *BatteryStatus) UnmarshalJSON(data []byte) error {
	type plain BatteryStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m BatteryStatus) MarshalJSON() ([]byte, error) {
	type plain BatteryStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// Bridge is an API object.
type Bridge struct {
	Clients    []string    `json:"clients"`
	Guid       *string     `json:"guid,omitzero"`
	ID         string      `json:"id"`
	Mac        string      `json:"mac"`
	MaxClients float64     `json:"maxClients"`
	ModelKey   string      `json:"modelKey"`
	Name       *string     `json:"name,omitzero"`
	Platform   *string     `json:"platform,omitzero"`
	State      DeviceState `json:"state"`
	Type       *string     `json:"type,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Bridge) UnmarshalJSON(data []byte) error {
	type plain Bridge
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Bridge) MarshalJSON() ([]byte, error) {
	type plain Bridge
	if m.ModelKey == "" {
		m.ModelKey = "bridge"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// BridgesPatchRequest is an API object.
type BridgesPatchRequest struct {
	Name *string `json:"name,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *BridgesPatchRequest) UnmarshalJSON(data []byte) error {
	type plain BridgesPatchRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m BridgesPatchRequest) MarshalJSON() ([]byte, error) {
	type plain BridgesPatchRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// Camera is an API object.
type Camera struct {
	ActivePatrolSlot    *float64            `json:"activePatrolSlot,omitzero"`
	FeatureFlags        CameraFeatureFlags  `json:"featureFlags"`
	Guid                *string             `json:"guid,omitzero"`
	HasPackageCamera    bool                `json:"hasPackageCamera"`
	HdrType             HdrType             `json:"hdrType"`
	ID                  string              `json:"id"`
	IsMicEnabled        bool                `json:"isMicEnabled"`
	LcdMessage          LcdMessageUnion     `json:"lcdMessage"`
	LedSettings         LedSettings         `json:"ledSettings"`
	Mac                 string              `json:"mac"`
	MicVolume           float64             `json:"micVolume"`
	ModelKey            string              `json:"modelKey"`
	Name                *string             `json:"name,omitzero"`
	OsdSettings         OsdSettings         `json:"osdSettings"`
	SmartDetectSettings SmartDetectSettings `json:"smartDetectSettings"`
	State               DeviceState         `json:"state"`
	Type                *string             `json:"type,omitzero"`
	VideoMode           VideoMode           `json:"videoMode"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Camera) UnmarshalJSON(data []byte) error {
	type plain Camera
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Camera) MarshalJSON() ([]byte, error) {
	type plain Camera
	if m.ModelKey == "" {
		m.ModelKey = "camera"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// CameraDigitalInputChangedEvent is an API object.
type CameraDigitalInputChangedEvent struct {
	Device   string                                 `json:"device"`
	End      *float64                               `json:"end,omitzero"`
	ID       string                                 `json:"id"`
	Metadata CameraDigitalInputChangedEventMetadata `json:"metadata"`
	ModelKey string                                 `json:"modelKey"`
	Start    float64                                `json:"start"`
	Type     string                                 `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CameraDigitalInputChangedEvent) UnmarshalJSON(data []byte) error {
	type plain CameraDigitalInputChangedEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CameraDigitalInputChangedEvent) MarshalJSON() ([]byte, error) {
	type plain CameraDigitalInputChangedEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "cameraDigitalInputChanged"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// CameraDigitalInputChangedEventMetadata is an API object.
type CameraDigitalInputChangedEventMetadata struct {
	InputChannel *CameraDigitalInputChangedEventMetadataInputChannel `json:"inputChannel,omitzero"`
	InputState   CameraDigitalInputChangedEventMetadataInputState    `json:"inputState"`
	InputToken   *CameraDigitalInputChangedEventMetadataInputToken   `json:"inputToken,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CameraDigitalInputChangedEventMetadata) UnmarshalJSON(data []byte) error {
	type plain CameraDigitalInputChangedEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CameraDigitalInputChangedEventMetadata) MarshalJSON() ([]byte, error) {
	type plain CameraDigitalInputChangedEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// CameraDigitalInputChangedEventMetadataInputChannel is an API object.
type CameraDigitalInputChangedEventMetadataInputChannel struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CameraDigitalInputChangedEventMetadataInputChannel) UnmarshalJSON(data []byte) error {
	type plain CameraDigitalInputChangedEventMetadataInputChannel
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CameraDigitalInputChangedEventMetadataInputChannel) MarshalJSON() ([]byte, error) {
	type plain CameraDigitalInputChangedEventMetadataInputChannel
	return core.EncodeObject(plain(m), m.Extra)
}

// CameraDigitalInputChangedEventMetadataInputState is an API object.
type CameraDigitalInputChangedEventMetadataInputState struct {
	Text CameraDigitalInputChangedEventMetadataInputStateText `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CameraDigitalInputChangedEventMetadataInputState) UnmarshalJSON(data []byte) error {
	type plain CameraDigitalInputChangedEventMetadataInputState
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CameraDigitalInputChangedEventMetadataInputState) MarshalJSON() ([]byte, error) {
	type plain CameraDigitalInputChangedEventMetadataInputState
	return core.EncodeObject(plain(m), m.Extra)
}

// CameraDigitalInputChangedEventMetadataInputStateText lists the known values. Newer values are kept as they are.
type CameraDigitalInputChangedEventMetadataInputStateText string

const (
	CameraDigitalInputChangedEventMetadataInputStateTextCircuitClosed CameraDigitalInputChangedEventMetadataInputStateText = "circuitClosed"
	CameraDigitalInputChangedEventMetadataInputStateTextCircuitOpen   CameraDigitalInputChangedEventMetadataInputStateText = "circuitOpen"
)

// CameraDigitalInputChangedEventMetadataInputToken is an API object.
type CameraDigitalInputChangedEventMetadataInputToken struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CameraDigitalInputChangedEventMetadataInputToken) UnmarshalJSON(data []byte) error {
	type plain CameraDigitalInputChangedEventMetadataInputToken
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CameraDigitalInputChangedEventMetadataInputToken) MarshalJSON() ([]byte, error) {
	type plain CameraDigitalInputChangedEventMetadataInputToken
	return core.EncodeObject(plain(m), m.Extra)
}

// CameraFeatureFlags is an API object.
type CameraFeatureFlags struct {
	HasHdr                bool                                     `json:"hasHdr"`
	HasLedStatus          bool                                     `json:"hasLedStatus"`
	HasMic                bool                                     `json:"hasMic"`
	HasSpeaker            bool                                     `json:"hasSpeaker"`
	SmartDetectAudioTypes []CameraFeatureFlagsSmartDetectAudioType `json:"smartDetectAudioTypes"`
	SmartDetectTypes      []CameraFeatureFlagsSmartDetectType      `json:"smartDetectTypes"`
	SupportFullHdSnapshot bool                                     `json:"supportFullHdSnapshot"`
	VideoModes            []CameraFeatureFlagsVideoMode            `json:"videoModes"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CameraFeatureFlags) UnmarshalJSON(data []byte) error {
	type plain CameraFeatureFlags
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CameraFeatureFlags) MarshalJSON() ([]byte, error) {
	type plain CameraFeatureFlags
	return core.EncodeObject(plain(m), m.Extra)
}

// CameraFeatureFlagsSmartDetectAudioType lists the known values. Newer values are kept as they are.
type CameraFeatureFlagsSmartDetectAudioType string

const (
	CameraFeatureFlagsSmartDetectAudioTypeAlrmSmoke      CameraFeatureFlagsSmartDetectAudioType = "alrmSmoke"
	CameraFeatureFlagsSmartDetectAudioTypeAlrmCmonx      CameraFeatureFlagsSmartDetectAudioType = "alrmCmonx"
	CameraFeatureFlagsSmartDetectAudioTypeAlrmSiren      CameraFeatureFlagsSmartDetectAudioType = "alrmSiren"
	CameraFeatureFlagsSmartDetectAudioTypeAlrmBabyCry    CameraFeatureFlagsSmartDetectAudioType = "alrmBabyCry"
	CameraFeatureFlagsSmartDetectAudioTypeAlrmSpeak      CameraFeatureFlagsSmartDetectAudioType = "alrmSpeak"
	CameraFeatureFlagsSmartDetectAudioTypeAlrmBark       CameraFeatureFlagsSmartDetectAudioType = "alrmBark"
	CameraFeatureFlagsSmartDetectAudioTypeAlrmBurglar    CameraFeatureFlagsSmartDetectAudioType = "alrmBurglar"
	CameraFeatureFlagsSmartDetectAudioTypeAlrmCarHorn    CameraFeatureFlagsSmartDetectAudioType = "alrmCarHorn"
	CameraFeatureFlagsSmartDetectAudioTypeAlrmGlassBreak CameraFeatureFlagsSmartDetectAudioType = "alrmGlassBreak"
)

// CameraFeatureFlagsSmartDetectType lists the known values. Newer values are kept as they are.
type CameraFeatureFlagsSmartDetectType string

const (
	CameraFeatureFlagsSmartDetectTypePerson       CameraFeatureFlagsSmartDetectType = "person"
	CameraFeatureFlagsSmartDetectTypeVehicle      CameraFeatureFlagsSmartDetectType = "vehicle"
	CameraFeatureFlagsSmartDetectTypePackage      CameraFeatureFlagsSmartDetectType = "package"
	CameraFeatureFlagsSmartDetectTypeLicensePlate CameraFeatureFlagsSmartDetectType = "licensePlate"
	CameraFeatureFlagsSmartDetectTypeFace         CameraFeatureFlagsSmartDetectType = "face"
	CameraFeatureFlagsSmartDetectTypeAnimal       CameraFeatureFlagsSmartDetectType = "animal"
)

// CameraFeatureFlagsVideoMode lists the known values. Newer values are kept as they are.
type CameraFeatureFlagsVideoMode string

const (
	CameraFeatureFlagsVideoModeDefault       CameraFeatureFlagsVideoMode = "default"
	CameraFeatureFlagsVideoModeHighFps       CameraFeatureFlagsVideoMode = "highFps"
	CameraFeatureFlagsVideoModeHomekit       CameraFeatureFlagsVideoMode = "homekit"
	CameraFeatureFlagsVideoModeSport         CameraFeatureFlagsVideoMode = "sport"
	CameraFeatureFlagsVideoModeSlowShutter   CameraFeatureFlagsVideoMode = "slowShutter"
	CameraFeatureFlagsVideoModeLprReflex     CameraFeatureFlagsVideoMode = "lprReflex"
	CameraFeatureFlagsVideoModeLprNoneReflex CameraFeatureFlagsVideoMode = "lprNoneReflex"
	CameraFeatureFlagsVideoModeAntiFlicker   CameraFeatureFlagsVideoMode = "antiFlicker"
)

// CameraMotionEvent is an API object.
type CameraMotionEvent struct {
	Device   string   `json:"device"`
	End      *float64 `json:"end,omitzero"`
	ID       string   `json:"id"`
	ModelKey string   `json:"modelKey"`
	Start    float64  `json:"start"`
	Type     string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CameraMotionEvent) UnmarshalJSON(data []byte) error {
	type plain CameraMotionEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CameraMotionEvent) MarshalJSON() ([]byte, error) {
	type plain CameraMotionEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "motion"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// CameraSmartDetectAudioEvent is an API object.
type CameraSmartDetectAudioEvent struct {
	Device           string                                       `json:"device"`
	End              *float64                                     `json:"end,omitzero"`
	ID               string                                       `json:"id"`
	ModelKey         string                                       `json:"modelKey"`
	SmartDetectTypes []CameraSmartDetectAudioEventSmartDetectType `json:"smartDetectTypes,omitzero"`
	Start            float64                                      `json:"start"`
	Type             string                                       `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CameraSmartDetectAudioEvent) UnmarshalJSON(data []byte) error {
	type plain CameraSmartDetectAudioEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CameraSmartDetectAudioEvent) MarshalJSON() ([]byte, error) {
	type plain CameraSmartDetectAudioEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "smartAudioDetect"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// CameraSmartDetectAudioEventSmartDetectType lists the known values. Newer values are kept as they are.
type CameraSmartDetectAudioEventSmartDetectType string

const (
	CameraSmartDetectAudioEventSmartDetectTypeAlrmSmoke      CameraSmartDetectAudioEventSmartDetectType = "alrmSmoke"
	CameraSmartDetectAudioEventSmartDetectTypeAlrmCmonx      CameraSmartDetectAudioEventSmartDetectType = "alrmCmonx"
	CameraSmartDetectAudioEventSmartDetectTypeAlrmSiren      CameraSmartDetectAudioEventSmartDetectType = "alrmSiren"
	CameraSmartDetectAudioEventSmartDetectTypeAlrmBabyCry    CameraSmartDetectAudioEventSmartDetectType = "alrmBabyCry"
	CameraSmartDetectAudioEventSmartDetectTypeAlrmSpeak      CameraSmartDetectAudioEventSmartDetectType = "alrmSpeak"
	CameraSmartDetectAudioEventSmartDetectTypeAlrmBark       CameraSmartDetectAudioEventSmartDetectType = "alrmBark"
	CameraSmartDetectAudioEventSmartDetectTypeAlrmBurglar    CameraSmartDetectAudioEventSmartDetectType = "alrmBurglar"
	CameraSmartDetectAudioEventSmartDetectTypeAlrmCarHorn    CameraSmartDetectAudioEventSmartDetectType = "alrmCarHorn"
	CameraSmartDetectAudioEventSmartDetectTypeAlrmGlassBreak CameraSmartDetectAudioEventSmartDetectType = "alrmGlassBreak"
)

// CameraSmartDetectLineEvent is an API object.
type CameraSmartDetectLineEvent struct {
	Device           string                                      `json:"device"`
	End              *float64                                    `json:"end,omitzero"`
	ID               string                                      `json:"id"`
	ModelKey         string                                      `json:"modelKey"`
	SmartDetectTypes []CameraSmartDetectLineEventSmartDetectType `json:"smartDetectTypes,omitzero"`
	Start            float64                                     `json:"start"`
	Type             string                                      `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CameraSmartDetectLineEvent) UnmarshalJSON(data []byte) error {
	type plain CameraSmartDetectLineEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CameraSmartDetectLineEvent) MarshalJSON() ([]byte, error) {
	type plain CameraSmartDetectLineEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "smartDetectLine"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// CameraSmartDetectLineEventSmartDetectType lists the known values. Newer values are kept as they are.
type CameraSmartDetectLineEventSmartDetectType string

const (
	CameraSmartDetectLineEventSmartDetectTypePerson       CameraSmartDetectLineEventSmartDetectType = "person"
	CameraSmartDetectLineEventSmartDetectTypeVehicle      CameraSmartDetectLineEventSmartDetectType = "vehicle"
	CameraSmartDetectLineEventSmartDetectTypePackage      CameraSmartDetectLineEventSmartDetectType = "package"
	CameraSmartDetectLineEventSmartDetectTypeLicensePlate CameraSmartDetectLineEventSmartDetectType = "licensePlate"
	CameraSmartDetectLineEventSmartDetectTypeFace         CameraSmartDetectLineEventSmartDetectType = "face"
	CameraSmartDetectLineEventSmartDetectTypeAnimal       CameraSmartDetectLineEventSmartDetectType = "animal"
)

// CameraSmartDetectLoiterEvent is an API object.
type CameraSmartDetectLoiterEvent struct {
	Device           string                                        `json:"device"`
	End              *float64                                      `json:"end,omitzero"`
	ID               string                                        `json:"id"`
	ModelKey         string                                        `json:"modelKey"`
	SmartDetectTypes []CameraSmartDetectLoiterEventSmartDetectType `json:"smartDetectTypes,omitzero"`
	Start            float64                                       `json:"start"`
	Type             string                                        `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CameraSmartDetectLoiterEvent) UnmarshalJSON(data []byte) error {
	type plain CameraSmartDetectLoiterEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CameraSmartDetectLoiterEvent) MarshalJSON() ([]byte, error) {
	type plain CameraSmartDetectLoiterEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "smartDetectLoiterZone"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// CameraSmartDetectLoiterEventSmartDetectType lists the known values. Newer values are kept as they are.
type CameraSmartDetectLoiterEventSmartDetectType string

const (
	CameraSmartDetectLoiterEventSmartDetectTypePerson       CameraSmartDetectLoiterEventSmartDetectType = "person"
	CameraSmartDetectLoiterEventSmartDetectTypeVehicle      CameraSmartDetectLoiterEventSmartDetectType = "vehicle"
	CameraSmartDetectLoiterEventSmartDetectTypePackage      CameraSmartDetectLoiterEventSmartDetectType = "package"
	CameraSmartDetectLoiterEventSmartDetectTypeLicensePlate CameraSmartDetectLoiterEventSmartDetectType = "licensePlate"
	CameraSmartDetectLoiterEventSmartDetectTypeFace         CameraSmartDetectLoiterEventSmartDetectType = "face"
	CameraSmartDetectLoiterEventSmartDetectTypeAnimal       CameraSmartDetectLoiterEventSmartDetectType = "animal"
)

// CameraSmartDetectZoneEvent is an API object.
type CameraSmartDetectZoneEvent struct {
	Device           string                                      `json:"device"`
	End              *float64                                    `json:"end,omitzero"`
	ID               string                                      `json:"id"`
	ModelKey         string                                      `json:"modelKey"`
	SmartDetectTypes []CameraSmartDetectZoneEventSmartDetectType `json:"smartDetectTypes,omitzero"`
	Start            float64                                     `json:"start"`
	Type             string                                      `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CameraSmartDetectZoneEvent) UnmarshalJSON(data []byte) error {
	type plain CameraSmartDetectZoneEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CameraSmartDetectZoneEvent) MarshalJSON() ([]byte, error) {
	type plain CameraSmartDetectZoneEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "smartDetectZone"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// CameraSmartDetectZoneEventSmartDetectType lists the known values. Newer values are kept as they are.
type CameraSmartDetectZoneEventSmartDetectType string

const (
	CameraSmartDetectZoneEventSmartDetectTypePerson       CameraSmartDetectZoneEventSmartDetectType = "person"
	CameraSmartDetectZoneEventSmartDetectTypeVehicle      CameraSmartDetectZoneEventSmartDetectType = "vehicle"
	CameraSmartDetectZoneEventSmartDetectTypePackage      CameraSmartDetectZoneEventSmartDetectType = "package"
	CameraSmartDetectZoneEventSmartDetectTypeLicensePlate CameraSmartDetectZoneEventSmartDetectType = "licensePlate"
	CameraSmartDetectZoneEventSmartDetectTypeFace         CameraSmartDetectZoneEventSmartDetectType = "face"
	CameraSmartDetectZoneEventSmartDetectTypeAnimal       CameraSmartDetectZoneEventSmartDetectType = "animal"
)

// CamerasCreateRtspsStreamRequest is an API object.
type CamerasCreateRtspsStreamRequest struct {
	Qualities []ChannelQuality `json:"qualities"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CamerasCreateRtspsStreamRequest) UnmarshalJSON(data []byte) error {
	type plain CamerasCreateRtspsStreamRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CamerasCreateRtspsStreamRequest) MarshalJSON() ([]byte, error) {
	type plain CamerasCreateRtspsStreamRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// CamerasPatchRequest is an API object.
type CamerasPatchRequest struct {
	HdrType             *HdrType                                `json:"hdrType,omitzero"`
	LcdMessage          *LcdMessage                             `json:"lcdMessage,omitzero"`
	LedSettings         *CamerasPatchRequestLedSettings         `json:"ledSettings,omitzero"`
	MicVolume           *float64                                `json:"micVolume,omitzero"`
	Name                *string                                 `json:"name,omitzero"`
	OsdSettings         *CamerasPatchRequestOsdSettings         `json:"osdSettings,omitzero"`
	SmartDetectSettings *CamerasPatchRequestSmartDetectSettings `json:"smartDetectSettings,omitzero"`
	VideoMode           *VideoMode                              `json:"videoMode,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CamerasPatchRequest) UnmarshalJSON(data []byte) error {
	type plain CamerasPatchRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CamerasPatchRequest) MarshalJSON() ([]byte, error) {
	type plain CamerasPatchRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// CamerasPatchRequestLedSettings is an API object.
type CamerasPatchRequestLedSettings struct {
	FloodLed   *bool `json:"floodLed,omitzero"`
	IsEnabled  *bool `json:"isEnabled,omitzero"`
	WelcomeLed *bool `json:"welcomeLed,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CamerasPatchRequestLedSettings) UnmarshalJSON(data []byte) error {
	type plain CamerasPatchRequestLedSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CamerasPatchRequestLedSettings) MarshalJSON() ([]byte, error) {
	type plain CamerasPatchRequestLedSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// CamerasPatchRequestOsdSettings is an API object.
type CamerasPatchRequestOsdSettings struct {
	IsDateEnabled   *bool               `json:"isDateEnabled,omitzero"`
	IsDebugEnabled  *bool               `json:"isDebugEnabled,omitzero"`
	IsLogoEnabled   *bool               `json:"isLogoEnabled,omitzero"`
	IsNameEnabled   *bool               `json:"isNameEnabled,omitzero"`
	OverlayLocation *OsdOverlayLocation `json:"overlayLocation,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CamerasPatchRequestOsdSettings) UnmarshalJSON(data []byte) error {
	type plain CamerasPatchRequestOsdSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CamerasPatchRequestOsdSettings) MarshalJSON() ([]byte, error) {
	type plain CamerasPatchRequestOsdSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// CamerasPatchRequestSmartDetectSettings is an API object.
type CamerasPatchRequestSmartDetectSettings struct {
	AudioTypes  []AudioType  `json:"audioTypes,omitzero"`
	ObjectTypes []ObjectType `json:"objectTypes,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CamerasPatchRequestSmartDetectSettings) UnmarshalJSON(data []byte) error {
	type plain CamerasPatchRequestSmartDetectSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CamerasPatchRequestSmartDetectSettings) MarshalJSON() ([]byte, error) {
	type plain CamerasPatchRequestSmartDetectSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// ChannelQuality lists the known values. Newer values are kept as they are.
type ChannelQuality string

const (
	ChannelQualityHigh    ChannelQuality = "high"
	ChannelQualityMedium  ChannelQuality = "medium"
	ChannelQualityLow     ChannelQuality = "low"
	ChannelQualityPackage ChannelQuality = "package"
)

// Chime is an API object.
type Chime struct {
	CameraIDs    []string       `json:"cameraIds"`
	Guid         *string        `json:"guid,omitzero"`
	ID           string         `json:"id"`
	Mac          string         `json:"mac"`
	ModelKey     string         `json:"modelKey"`
	Name         *string        `json:"name,omitzero"`
	RingSettings []RingSettings `json:"ringSettings"`
	State        DeviceState    `json:"state"`
	Type         *string        `json:"type,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Chime) UnmarshalJSON(data []byte) error {
	type plain Chime
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Chime) MarshalJSON() ([]byte, error) {
	type plain Chime
	if m.ModelKey == "" {
		m.ModelKey = "chime"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ChimesPatchRequest is an API object.
type ChimesPatchRequest struct {
	CameraIDs    []string       `json:"cameraIds,omitzero"`
	Name         *string        `json:"name,omitzero"`
	RingSettings []RingSettings `json:"ringSettings,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ChimesPatchRequest) UnmarshalJSON(data []byte) error {
	type plain ChimesPatchRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ChimesPatchRequest) MarshalJSON() ([]byte, error) {
	type plain ChimesPatchRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// CreatedRtspsStreams is an API object.
type CreatedRtspsStreams struct {
	High    *string `json:"high,omitzero"`
	Low     *string `json:"low,omitzero"`
	Medium  *string `json:"medium,omitzero"`
	Package *string `json:"package,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CreatedRtspsStreams) UnmarshalJSON(data []byte) error {
	type plain CreatedRtspsStreams
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CreatedRtspsStreams) MarshalJSON() ([]byte, error) {
	type plain CreatedRtspsStreams
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceEvent is an API object.
type DeviceEvent struct {
	Item json.RawMessage `json:"item,omitzero"`
	Type string          `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DeviceEvent) UnmarshalJSON(data []byte) error {
	type plain DeviceEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DeviceEvent) MarshalJSON() ([]byte, error) {
	type plain DeviceEvent
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceState lists the known values. Newer values are kept as they are.
type DeviceState string

const (
	DeviceStateConnected    DeviceState = "CONNECTED"
	DeviceStateConnecting   DeviceState = "CONNECTING"
	DeviceStateDisconnected DeviceState = "DISCONNECTED"
)

// DoorbellSettings is an API object.
type DoorbellSettings struct {
	CustomImages                 []DoorbellSettingsCustomImage `json:"customImages,omitzero"`
	CustomMessages               []string                      `json:"customMessages,omitzero"`
	DefaultMessageResetTimeoutMs *float64                      `json:"defaultMessageResetTimeoutMs,omitzero"`
	DefaultMessageText           *string                       `json:"defaultMessageText,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DoorbellSettings) UnmarshalJSON(data []byte) error {
	type plain DoorbellSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DoorbellSettings) MarshalJSON() ([]byte, error) {
	type plain DoorbellSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// DoorbellSettingsCustomImage is an API object.
type DoorbellSettingsCustomImage struct {
	Preview string `json:"preview"`
	Sprite  string `json:"sprite"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DoorbellSettingsCustomImage) UnmarshalJSON(data []byte) error {
	type plain DoorbellSettingsCustomImage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DoorbellSettingsCustomImage) MarshalJSON() ([]byte, error) {
	type plain DoorbellSettingsCustomImage
	return core.EncodeObject(plain(m), m.Extra)
}

// Event holds one of its variants. Only Raw is set when the type is newer than this SDK.
type Event struct {
	AlarmHubBatteryConnectedEvent  *AlarmHubBatteryConnectedEvent
	AlarmHubBatteryLowEvent        *AlarmHubBatteryLowEvent
	AlarmHubButtonPressEvent       *AlarmHubButtonPressEvent
	AlarmHubDeviceTamperEvent      *AlarmHubDeviceTamperEvent
	AlarmHubEntryClosedEvent       *AlarmHubEntryClosedEvent
	AlarmHubEntryOpenedEvent       *AlarmHubEntryOpenedEvent
	AlarmHubGlassBreakEvent        *AlarmHubGlassBreakEvent
	AlarmHubMotionEvent            *AlarmHubMotionEvent
	AlarmHubRelaySwitchedEvent     *AlarmHubRelaySwitchedEvent
	AlarmHubSmokeEvent             *AlarmHubSmokeEvent
	AlarmHubTamperEvent            *AlarmHubTamperEvent
	CameraDigitalInputChangedEvent *CameraDigitalInputChangedEvent
	CameraMotionEvent              *CameraMotionEvent
	CameraSmartDetectAudioEvent    *CameraSmartDetectAudioEvent
	CameraSmartDetectLineEvent     *CameraSmartDetectLineEvent
	CameraSmartDetectLoiterEvent   *CameraSmartDetectLoiterEvent
	CameraSmartDetectZoneEvent     *CameraSmartDetectZoneEvent
	FingerprintIdentifiedEvent     *FingerprintIdentifiedEvent
	LightMotionEvent               *LightMotionEvent
	NfcCardScannedEvent            *NfcCardScannedEvent
	RelayInputChangedEvent         *RelayInputChangedEvent
	RingEvent                      *RingEvent
	SensorAlarmEvent               *SensorAlarmEvent
	SensorBatteryLowEvent          *SensorBatteryLowEvent
	SensorButtonPressedEvent       *SensorButtonPressedEvent
	SensorClosedEvent              *SensorClosedEvent
	SensorCoFaultEvent             *SensorCoFaultEvent
	SensorExtremeValueEvent        *SensorExtremeValueEvent
	SensorMotionEvent              *SensorMotionEvent
	SensorOpenEvent                *SensorOpenEvent
	SensorSmokeBatteryLowEvent     *SensorSmokeBatteryLowEvent
	SensorSmokeEndOfLifeEvent      *SensorSmokeEndOfLifeEvent
	SensorSmokeFaultEvent          *SensorSmokeFaultEvent
	SensorSmokeNeedsCleaningEvent  *SensorSmokeNeedsCleaningEvent
	SensorSmokeTestEvent           *SensorSmokeTestEvent
	SensorTamperEvent              *SensorTamperEvent
	SensorVapeEvent                *SensorVapeEvent
	SensorWaterLeakEvent           *SensorWaterLeakEvent
	Raw                            json.RawMessage
}

func (m *Event) UnmarshalJSON(data []byte) error {
	*m = Event{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "alarmHubBatteryConnected":
		return json.Unmarshal(data, &m.AlarmHubBatteryConnectedEvent)
	case "alarmHubBatteryLow":
		return json.Unmarshal(data, &m.AlarmHubBatteryLowEvent)
	case "alarmHubButtonPress":
		return json.Unmarshal(data, &m.AlarmHubButtonPressEvent)
	case "alarmHubDeviceTamper":
		return json.Unmarshal(data, &m.AlarmHubDeviceTamperEvent)
	case "alarmHubEntryClosed":
		return json.Unmarshal(data, &m.AlarmHubEntryClosedEvent)
	case "alarmHubEntryOpened":
		return json.Unmarshal(data, &m.AlarmHubEntryOpenedEvent)
	case "alarmHubGlassBreak":
		return json.Unmarshal(data, &m.AlarmHubGlassBreakEvent)
	case "alarmHubMotion":
		return json.Unmarshal(data, &m.AlarmHubMotionEvent)
	case "alarmHubRelaySwitched":
		return json.Unmarshal(data, &m.AlarmHubRelaySwitchedEvent)
	case "alarmHubSmoke":
		return json.Unmarshal(data, &m.AlarmHubSmokeEvent)
	case "alarmHubTamper":
		return json.Unmarshal(data, &m.AlarmHubTamperEvent)
	case "cameraDigitalInputChanged":
		return json.Unmarshal(data, &m.CameraDigitalInputChangedEvent)
	case "motion":
		return json.Unmarshal(data, &m.CameraMotionEvent)
	case "smartAudioDetect":
		return json.Unmarshal(data, &m.CameraSmartDetectAudioEvent)
	case "smartDetectLine":
		return json.Unmarshal(data, &m.CameraSmartDetectLineEvent)
	case "smartDetectLoiterZone":
		return json.Unmarshal(data, &m.CameraSmartDetectLoiterEvent)
	case "smartDetectZone":
		return json.Unmarshal(data, &m.CameraSmartDetectZoneEvent)
	case "fingerprintIdentified":
		return json.Unmarshal(data, &m.FingerprintIdentifiedEvent)
	case "lightMotion":
		return json.Unmarshal(data, &m.LightMotionEvent)
	case "nfcCardScanned":
		return json.Unmarshal(data, &m.NfcCardScannedEvent)
	case "relayInputChanged":
		return json.Unmarshal(data, &m.RelayInputChangedEvent)
	case "ring":
		return json.Unmarshal(data, &m.RingEvent)
	case "sensorAlarm":
		return json.Unmarshal(data, &m.SensorAlarmEvent)
	case "sensorBatteryLow":
		return json.Unmarshal(data, &m.SensorBatteryLowEvent)
	case "sensorButtonPressed":
		return json.Unmarshal(data, &m.SensorButtonPressedEvent)
	case "sensorClosed":
		return json.Unmarshal(data, &m.SensorClosedEvent)
	case "sensorCoFault":
		return json.Unmarshal(data, &m.SensorCoFaultEvent)
	case "sensorExtremeValues":
		return json.Unmarshal(data, &m.SensorExtremeValueEvent)
	case "sensorMotion":
		return json.Unmarshal(data, &m.SensorMotionEvent)
	case "sensorOpened":
		return json.Unmarshal(data, &m.SensorOpenEvent)
	case "sensorSmokeBatteryLow":
		return json.Unmarshal(data, &m.SensorSmokeBatteryLowEvent)
	case "sensorSmokeEndOfLife":
		return json.Unmarshal(data, &m.SensorSmokeEndOfLifeEvent)
	case "sensorSmokeFault":
		return json.Unmarshal(data, &m.SensorSmokeFaultEvent)
	case "sensorSmokeNeedsCleaning":
		return json.Unmarshal(data, &m.SensorSmokeNeedsCleaningEvent)
	case "sensorSmokeTest":
		return json.Unmarshal(data, &m.SensorSmokeTestEvent)
	case "sensorTamper":
		return json.Unmarshal(data, &m.SensorTamperEvent)
	case "sensorVape":
		return json.Unmarshal(data, &m.SensorVapeEvent)
	case "sensorWaterLeak":
		return json.Unmarshal(data, &m.SensorWaterLeakEvent)
	}
	return nil
}

func (m Event) MarshalJSON() ([]byte, error) {
	switch {
	case m.AlarmHubBatteryConnectedEvent != nil:
		return json.Marshal(m.AlarmHubBatteryConnectedEvent)
	case m.AlarmHubBatteryLowEvent != nil:
		return json.Marshal(m.AlarmHubBatteryLowEvent)
	case m.AlarmHubButtonPressEvent != nil:
		return json.Marshal(m.AlarmHubButtonPressEvent)
	case m.AlarmHubDeviceTamperEvent != nil:
		return json.Marshal(m.AlarmHubDeviceTamperEvent)
	case m.AlarmHubEntryClosedEvent != nil:
		return json.Marshal(m.AlarmHubEntryClosedEvent)
	case m.AlarmHubEntryOpenedEvent != nil:
		return json.Marshal(m.AlarmHubEntryOpenedEvent)
	case m.AlarmHubGlassBreakEvent != nil:
		return json.Marshal(m.AlarmHubGlassBreakEvent)
	case m.AlarmHubMotionEvent != nil:
		return json.Marshal(m.AlarmHubMotionEvent)
	case m.AlarmHubRelaySwitchedEvent != nil:
		return json.Marshal(m.AlarmHubRelaySwitchedEvent)
	case m.AlarmHubSmokeEvent != nil:
		return json.Marshal(m.AlarmHubSmokeEvent)
	case m.AlarmHubTamperEvent != nil:
		return json.Marshal(m.AlarmHubTamperEvent)
	case m.CameraDigitalInputChangedEvent != nil:
		return json.Marshal(m.CameraDigitalInputChangedEvent)
	case m.CameraMotionEvent != nil:
		return json.Marshal(m.CameraMotionEvent)
	case m.CameraSmartDetectAudioEvent != nil:
		return json.Marshal(m.CameraSmartDetectAudioEvent)
	case m.CameraSmartDetectLineEvent != nil:
		return json.Marshal(m.CameraSmartDetectLineEvent)
	case m.CameraSmartDetectLoiterEvent != nil:
		return json.Marshal(m.CameraSmartDetectLoiterEvent)
	case m.CameraSmartDetectZoneEvent != nil:
		return json.Marshal(m.CameraSmartDetectZoneEvent)
	case m.FingerprintIdentifiedEvent != nil:
		return json.Marshal(m.FingerprintIdentifiedEvent)
	case m.LightMotionEvent != nil:
		return json.Marshal(m.LightMotionEvent)
	case m.NfcCardScannedEvent != nil:
		return json.Marshal(m.NfcCardScannedEvent)
	case m.RelayInputChangedEvent != nil:
		return json.Marshal(m.RelayInputChangedEvent)
	case m.RingEvent != nil:
		return json.Marshal(m.RingEvent)
	case m.SensorAlarmEvent != nil:
		return json.Marshal(m.SensorAlarmEvent)
	case m.SensorBatteryLowEvent != nil:
		return json.Marshal(m.SensorBatteryLowEvent)
	case m.SensorButtonPressedEvent != nil:
		return json.Marshal(m.SensorButtonPressedEvent)
	case m.SensorClosedEvent != nil:
		return json.Marshal(m.SensorClosedEvent)
	case m.SensorCoFaultEvent != nil:
		return json.Marshal(m.SensorCoFaultEvent)
	case m.SensorExtremeValueEvent != nil:
		return json.Marshal(m.SensorExtremeValueEvent)
	case m.SensorMotionEvent != nil:
		return json.Marshal(m.SensorMotionEvent)
	case m.SensorOpenEvent != nil:
		return json.Marshal(m.SensorOpenEvent)
	case m.SensorSmokeBatteryLowEvent != nil:
		return json.Marshal(m.SensorSmokeBatteryLowEvent)
	case m.SensorSmokeEndOfLifeEvent != nil:
		return json.Marshal(m.SensorSmokeEndOfLifeEvent)
	case m.SensorSmokeFaultEvent != nil:
		return json.Marshal(m.SensorSmokeFaultEvent)
	case m.SensorSmokeNeedsCleaningEvent != nil:
		return json.Marshal(m.SensorSmokeNeedsCleaningEvent)
	case m.SensorSmokeTestEvent != nil:
		return json.Marshal(m.SensorSmokeTestEvent)
	case m.SensorTamperEvent != nil:
		return json.Marshal(m.SensorTamperEvent)
	case m.SensorVapeEvent != nil:
		return json.Marshal(m.SensorVapeEvent)
	case m.SensorWaterLeakEvent != nil:
		return json.Marshal(m.SensorWaterLeakEvent)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// EventAdd is an API object.
type EventAdd struct {
	Item Event  `json:"item"`
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *EventAdd) UnmarshalJSON(data []byte) error {
	type plain EventAdd
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m EventAdd) MarshalJSON() ([]byte, error) {
	type plain EventAdd
	if m.Type == "" {
		m.Type = "add"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// EventUpdate is an API object.
type EventUpdate struct {
	Item Event  `json:"item"`
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *EventUpdate) UnmarshalJSON(data []byte) error {
	type plain EventUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m EventUpdate) MarshalJSON() ([]byte, error) {
	type plain EventUpdate
	if m.Type == "" {
		m.Type = "update"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ExistingRtspsStreams is an API object.
type ExistingRtspsStreams struct {
	High    *string `json:"high,omitzero"`
	Low     *string `json:"low,omitzero"`
	Medium  *string `json:"medium,omitzero"`
	Package *string `json:"package,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExistingRtspsStreams) UnmarshalJSON(data []byte) error {
	type plain ExistingRtspsStreams
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExistingRtspsStreams) MarshalJSON() ([]byte, error) {
	type plain ExistingRtspsStreams
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfile is an API object.
type ExternalArmProfile struct {
	ActivationDelay     *float64                    `json:"activation_delay,omitzero"`
	ActiveBreachID      *float64                    `json:"active_breach_id,omitzero"`
	AlarmIDs            []string                    `json:"alarm_ids"`
	ArmsWithoutPin      *bool                       `json:"arms_without_pin,omitzero"`
	CreatedAt           string                      `json:"created_at"`
	CreatedBy           *string                     `json:"created_by,omitzero"`
	DeactivationDelay   *float64                    `json:"deactivation_delay,omitzero"`
	HasPin              *bool                       `json:"has_pin,omitzero"`
	ID                  string                      `json:"id"`
	Schedule            *ExternalArmProfileSchedule `json:"schedule,omitzero"`
	SkipsPinLockout     *bool                       `json:"skips_pin_lockout,omitzero"`
	State               ExternalArmProfileState     `json:"state"`
	StatePromotionDueAt *string                     `json:"state_promotion_due_at,omitzero"`
	StateSetAt          *string                     `json:"state_set_at,omitzero"`
	Title               string                      `json:"title"`
	UpdatedAt           *string                     `json:"updated_at,omitzero"`
	UpdatedBy           *string                     `json:"updated_by,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfile) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfile
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfile) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfile
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDay holds one of its variants. Only Raw is set when the type is newer than this SDK.
type ExternalArmProfileDay struct {
	ExternalArmProfileDayAllDay    *ExternalArmProfileDayAllDay
	ExternalArmProfileDayIntervals *ExternalArmProfileDayIntervals
	Raw                            json.RawMessage
}

func (m *ExternalArmProfileDay) UnmarshalJSON(data []byte) error {
	*m = ExternalArmProfileDay{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "all_day":
		return json.Unmarshal(data, &m.ExternalArmProfileDayAllDay)
	case "intervals":
		return json.Unmarshal(data, &m.ExternalArmProfileDayIntervals)
	}
	return nil
}

func (m ExternalArmProfileDay) MarshalJSON() ([]byte, error) {
	switch {
	case m.ExternalArmProfileDayAllDay != nil:
		return json.Marshal(m.ExternalArmProfileDayAllDay)
	case m.ExternalArmProfileDayIntervals != nil:
		return json.Marshal(m.ExternalArmProfileDayIntervals)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// ExternalArmProfileDayAllDay is an API object.
type ExternalArmProfileDayAllDay struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayAllDay) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayAllDay
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayAllDay) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayAllDay
	if m.Type == "" {
		m.Type = "all_day"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDayIntervals is an API object.
type ExternalArmProfileDayIntervals struct {
	Entries []ExternalArmProfileDayIntervalsEntry `json:"entries"`
	Type    string                                `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayIntervals) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayIntervals
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayIntervals) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayIntervals
	if m.Type == "" {
		m.Type = "intervals"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDayIntervalsEntry is an API object.
type ExternalArmProfileDayIntervalsEntry struct {
	End   ExternalArmProfileDayIntervalsEntryEnd   `json:"end"`
	Start ExternalArmProfileDayIntervalsEntryStart `json:"start"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayIntervalsEntry) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayIntervalsEntry
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayIntervalsEntry) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayIntervalsEntry
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDayIntervalsEntryEnd is an API object.
type ExternalArmProfileDayIntervalsEntryEnd struct {
	Hour   float64 `json:"hour"`
	Minute float64 `json:"minute"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayIntervalsEntryEnd) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayIntervalsEntryEnd
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayIntervalsEntryEnd) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayIntervalsEntryEnd
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDayIntervalsEntryStart is an API object.
type ExternalArmProfileDayIntervalsEntryStart struct {
	Hour   float64 `json:"hour"`
	Minute float64 `json:"minute"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayIntervalsEntryStart) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayIntervalsEntryStart
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayIntervalsEntryStart) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayIntervalsEntryStart
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDayPatch holds one of its variants. Only Raw is set when the type is newer than this SDK.
type ExternalArmProfileDayPatch struct {
	ExternalArmProfileDayPatchAllDay    *ExternalArmProfileDayPatchAllDay
	ExternalArmProfileDayPatchIntervals *ExternalArmProfileDayPatchIntervals
	Raw                                 json.RawMessage
}

func (m *ExternalArmProfileDayPatch) UnmarshalJSON(data []byte) error {
	*m = ExternalArmProfileDayPatch{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "all_day":
		return json.Unmarshal(data, &m.ExternalArmProfileDayPatchAllDay)
	case "intervals":
		return json.Unmarshal(data, &m.ExternalArmProfileDayPatchIntervals)
	}
	return nil
}

func (m ExternalArmProfileDayPatch) MarshalJSON() ([]byte, error) {
	switch {
	case m.ExternalArmProfileDayPatchAllDay != nil:
		return json.Marshal(m.ExternalArmProfileDayPatchAllDay)
	case m.ExternalArmProfileDayPatchIntervals != nil:
		return json.Marshal(m.ExternalArmProfileDayPatchIntervals)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// ExternalArmProfileDayPatchAllDay is an API object.
type ExternalArmProfileDayPatchAllDay struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayPatchAllDay) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayPatchAllDay
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayPatchAllDay) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayPatchAllDay
	if m.Type == "" {
		m.Type = "all_day"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDayPatchIntervals is an API object.
type ExternalArmProfileDayPatchIntervals struct {
	Entries []ExternalArmProfileDayPatchIntervalsEntry `json:"entries"`
	Type    string                                     `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayPatchIntervals) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayPatchIntervals
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayPatchIntervals) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayPatchIntervals
	if m.Type == "" {
		m.Type = "intervals"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDayPatchIntervalsEntry is an API object.
type ExternalArmProfileDayPatchIntervalsEntry struct {
	End   ExternalArmProfileDayPatchIntervalsEntryEnd   `json:"end"`
	Start ExternalArmProfileDayPatchIntervalsEntryStart `json:"start"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayPatchIntervalsEntry) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayPatchIntervalsEntry
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayPatchIntervalsEntry) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayPatchIntervalsEntry
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDayPatchIntervalsEntryEnd is an API object.
type ExternalArmProfileDayPatchIntervalsEntryEnd struct {
	Hour   float64 `json:"hour"`
	Minute float64 `json:"minute"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayPatchIntervalsEntryEnd) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayPatchIntervalsEntryEnd
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayPatchIntervalsEntryEnd) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayPatchIntervalsEntryEnd
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDayPatchIntervalsEntryStart is an API object.
type ExternalArmProfileDayPatchIntervalsEntryStart struct {
	Hour   int64 `json:"hour"`
	Minute int64 `json:"minute"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayPatchIntervalsEntryStart) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayPatchIntervalsEntryStart
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayPatchIntervalsEntryStart) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayPatchIntervalsEntryStart
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDayRequest holds one of its variants. Only Raw is set when the type is newer than this SDK.
type ExternalArmProfileDayRequest struct {
	ExternalArmProfileDayRequestAllDay    *ExternalArmProfileDayRequestAllDay
	ExternalArmProfileDayRequestIntervals *ExternalArmProfileDayRequestIntervals
	Raw                                   json.RawMessage
}

func (m *ExternalArmProfileDayRequest) UnmarshalJSON(data []byte) error {
	*m = ExternalArmProfileDayRequest{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "all_day":
		return json.Unmarshal(data, &m.ExternalArmProfileDayRequestAllDay)
	case "intervals":
		return json.Unmarshal(data, &m.ExternalArmProfileDayRequestIntervals)
	}
	return nil
}

func (m ExternalArmProfileDayRequest) MarshalJSON() ([]byte, error) {
	switch {
	case m.ExternalArmProfileDayRequestAllDay != nil:
		return json.Marshal(m.ExternalArmProfileDayRequestAllDay)
	case m.ExternalArmProfileDayRequestIntervals != nil:
		return json.Marshal(m.ExternalArmProfileDayRequestIntervals)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// ExternalArmProfileDayRequestAllDay is an API object.
type ExternalArmProfileDayRequestAllDay struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayRequestAllDay) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayRequestAllDay
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayRequestAllDay) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayRequestAllDay
	if m.Type == "" {
		m.Type = "all_day"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDayRequestIntervals is an API object.
type ExternalArmProfileDayRequestIntervals struct {
	Entries []ExternalArmProfileDayRequestIntervalsEntry `json:"entries"`
	Type    string                                       `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayRequestIntervals) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayRequestIntervals
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayRequestIntervals) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayRequestIntervals
	if m.Type == "" {
		m.Type = "intervals"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDayRequestIntervalsEntry is an API object.
type ExternalArmProfileDayRequestIntervalsEntry struct {
	End   ExternalArmProfileDayRequestIntervalsEntryEnd   `json:"end"`
	Start ExternalArmProfileDayRequestIntervalsEntryStart `json:"start"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayRequestIntervalsEntry) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayRequestIntervalsEntry
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayRequestIntervalsEntry) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayRequestIntervalsEntry
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDayRequestIntervalsEntryEnd is an API object.
type ExternalArmProfileDayRequestIntervalsEntryEnd struct {
	Hour   float64 `json:"hour"`
	Minute float64 `json:"minute"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayRequestIntervalsEntryEnd) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayRequestIntervalsEntryEnd
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayRequestIntervalsEntryEnd) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayRequestIntervalsEntryEnd
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileDayRequestIntervalsEntryStart is an API object.
type ExternalArmProfileDayRequestIntervalsEntryStart struct {
	Hour   int64 `json:"hour"`
	Minute int64 `json:"minute"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileDayRequestIntervalsEntryStart) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileDayRequestIntervalsEntryStart
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileDayRequestIntervalsEntryStart) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileDayRequestIntervalsEntryStart
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfilePatch is an API object.
type ExternalArmProfilePatch struct {
	ActivationDelay   *int64                           `json:"activation_delay,omitzero"`
	AlarmIDs          []string                         `json:"alarm_ids,omitzero"`
	DeactivationDelay *int64                           `json:"deactivation_delay,omitzero"`
	PinCode           *string                          `json:"pin_code,omitzero"`
	PinCodes          []ExternalArmProfilePatchPinCode `json:"pin_codes,omitzero"`
	Schedule          *ExternalArmProfilePatchSchedule `json:"schedule,omitzero"`
	Title             *string                          `json:"title,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfilePatch) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfilePatch
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfilePatch) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfilePatch
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfilePatchPinCode is an API object.
type ExternalArmProfilePatchPinCode struct {
	Code  string `json:"code"`
	Title string `json:"title"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfilePatchPinCode) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfilePatchPinCode
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfilePatchPinCode) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfilePatchPinCode
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfilePatchSchedule is an API object.
type ExternalArmProfilePatchSchedule struct {
	Fri *ExternalArmProfileDayPatch `json:"fri,omitzero"`
	Mon *ExternalArmProfileDayPatch `json:"mon,omitzero"`
	Sat *ExternalArmProfileDayPatch `json:"sat,omitzero"`
	Sun *ExternalArmProfileDayPatch `json:"sun,omitzero"`
	Thu *ExternalArmProfileDayPatch `json:"thu,omitzero"`
	Tue *ExternalArmProfileDayPatch `json:"tue,omitzero"`
	Wed *ExternalArmProfileDayPatch `json:"wed,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfilePatchSchedule) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfilePatchSchedule
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfilePatchSchedule) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfilePatchSchedule
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileRequest is an API object.
type ExternalArmProfileRequest struct {
	ActivationDelay   *int64                             `json:"activation_delay,omitzero"`
	AlarmIDs          []string                           `json:"alarm_ids,omitzero"`
	DeactivationDelay *int64                             `json:"deactivation_delay,omitzero"`
	PinCode           *string                            `json:"pin_code,omitzero"`
	PinCodes          []ExternalArmProfileRequestPinCode `json:"pin_codes,omitzero"`
	Schedule          *ExternalArmProfileRequestSchedule `json:"schedule,omitzero"`
	Title             string                             `json:"title"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileRequest) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileRequest) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileRequestPinCode is an API object.
type ExternalArmProfileRequestPinCode struct {
	Code  string `json:"code"`
	Title string `json:"title"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileRequestPinCode) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileRequestPinCode
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileRequestPinCode) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileRequestPinCode
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileRequestSchedule is an API object.
type ExternalArmProfileRequestSchedule struct {
	Fri *ExternalArmProfileDayRequest `json:"fri,omitzero"`
	Mon *ExternalArmProfileDayRequest `json:"mon,omitzero"`
	Sat *ExternalArmProfileDayRequest `json:"sat,omitzero"`
	Sun *ExternalArmProfileDayRequest `json:"sun,omitzero"`
	Thu *ExternalArmProfileDayRequest `json:"thu,omitzero"`
	Tue *ExternalArmProfileDayRequest `json:"tue,omitzero"`
	Wed *ExternalArmProfileDayRequest `json:"wed,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileRequestSchedule) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileRequestSchedule
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileRequestSchedule) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileRequestSchedule
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileSchedule is an API object.
type ExternalArmProfileSchedule struct {
	Fri *ExternalArmProfileDay `json:"fri,omitzero"`
	Mon *ExternalArmProfileDay `json:"mon,omitzero"`
	Sat *ExternalArmProfileDay `json:"sat,omitzero"`
	Sun *ExternalArmProfileDay `json:"sun,omitzero"`
	Thu *ExternalArmProfileDay `json:"thu,omitzero"`
	Tue *ExternalArmProfileDay `json:"tue,omitzero"`
	Wed *ExternalArmProfileDay `json:"wed,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ExternalArmProfileSchedule) UnmarshalJSON(data []byte) error {
	type plain ExternalArmProfileSchedule
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ExternalArmProfileSchedule) MarshalJSON() ([]byte, error) {
	type plain ExternalArmProfileSchedule
	return core.EncodeObject(plain(m), m.Extra)
}

// ExternalArmProfileState lists the known values. Newer values are kept as they are.
type ExternalArmProfileState string

const (
	ExternalArmProfileStateBreached  ExternalArmProfileState = "breached"
	ExternalArmProfileStateBreaching ExternalArmProfileState = "breaching"
	ExternalArmProfileStateArmed     ExternalArmProfileState = "armed"
	ExternalArmProfileStateDisarmed  ExternalArmProfileState = "disarmed"
	ExternalArmProfileStateArming    ExternalArmProfileState = "arming"
)

// FileSchema is an API object.
type FileSchema struct {
	Name         string        `json:"name"`
	OriginalName *string       `json:"originalName,omitzero"`
	Path         string        `json:"path"`
	Type         AssetFileType `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FileSchema) UnmarshalJSON(data []byte) error {
	type plain FileSchema
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FileSchema) MarshalJSON() ([]byte, error) {
	type plain FileSchema
	return core.EncodeObject(plain(m), m.Extra)
}

// FingerprintIdentifiedEvent is an API object.
type FingerprintIdentifiedEvent struct {
	Device   string              `json:"device"`
	End      *float64            `json:"end,omitzero"`
	ID       string              `json:"id"`
	Metadata FingerprintMetadata `json:"metadata"`
	ModelKey string              `json:"modelKey"`
	Start    float64             `json:"start"`
	Type     string              `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FingerprintIdentifiedEvent) UnmarshalJSON(data []byte) error {
	type plain FingerprintIdentifiedEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FingerprintIdentifiedEvent) MarshalJSON() ([]byte, error) {
	type plain FingerprintIdentifiedEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "fingerprintIdentified"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FingerprintMetadata is an API object.
type FingerprintMetadata struct {
	Fingerprint FingerprintMetadataFingerprint `json:"fingerprint"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FingerprintMetadata) UnmarshalJSON(data []byte) error {
	type plain FingerprintMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FingerprintMetadata) MarshalJSON() ([]byte, error) {
	type plain FingerprintMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// FingerprintMetadataFingerprint is an API object.
type FingerprintMetadataFingerprint struct {
	UlpID *string `json:"ulpId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FingerprintMetadataFingerprint) UnmarshalJSON(data []byte) error {
	type plain FingerprintMetadataFingerprint
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FingerprintMetadataFingerprint) MarshalJSON() ([]byte, error) {
	type plain FingerprintMetadataFingerprint
	return core.EncodeObject(plain(m), m.Extra)
}

// Fob is an API object.
type Fob struct {
	ArmControlSettings      FobArmControlSettings   `json:"armControlSettings"`
	AwayState               FobAwayState            `json:"awayState"`
	ButtonLabels            FobButtonLabels         `json:"buttonLabels"`
	FeatureFlags            FobFeatureFlags         `json:"featureFlags"`
	Guid                    *string                 `json:"guid,omitzero"`
	ID                      string                  `json:"id"`
	KeypadSettings          FobKeypadSettings       `json:"keypadSettings"`
	Mac                     string                  `json:"mac"`
	ModelKey                string                  `json:"modelKey"`
	Name                    *string                 `json:"name,omitzero"`
	State                   DeviceState             `json:"state"`
	Type                    *string                 `json:"type,omitzero"`
	WirelessConnectionState WirelessConnectionState `json:"wirelessConnectionState"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Fob) UnmarshalJSON(data []byte) error {
	type plain Fob
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Fob) MarshalJSON() ([]byte, error) {
	type plain Fob
	if m.ModelKey == "" {
		m.ModelKey = "fob"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FobArmControlSettings is an API object.
type FobArmControlSettings struct {
	ArmProfileID   *string `json:"armProfileId,omitzero"`
	Enabled        bool    `json:"enabled"`
	NightProfileID *string `json:"nightProfileId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FobArmControlSettings) UnmarshalJSON(data []byte) error {
	type plain FobArmControlSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FobArmControlSettings) MarshalJSON() ([]byte, error) {
	type plain FobArmControlSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// FobAwayState lists the known values. Newer values are kept as they are.
type FobAwayState string

const (
	FobAwayStateOnline            FobAwayState = "ONLINE"
	FobAwayStateRecentlySeen      FobAwayState = "RECENTLY_SEEN"
	FobAwayStateNoRecentHeartbeat FobAwayState = "NO_RECENT_HEARTBEAT"
	FobAwayStateDeviceLost        FobAwayState = "DEVICE_LOST"
)

// FobButton lists the known values. Newer values are kept as they are.
type FobButton string

const (
	FobButtonFunction       FobButton = "function"
	FobButtonAlarmHubButton FobButton = "alarmHubButton"
	FobButtonArm            FobButton = "arm"
	FobButtonDisarm         FobButton = "disarm"
	FobButtonNight          FobButton = "night"
	FobButtonPanic          FobButton = "panic"
	FobButtonLeft           FobButton = "left"
	FobButtonRight          FobButton = "right"
	FobButtonInput1         FobButton = "input1"
	FobButtonInput2         FobButton = "input2"
	FobButtonMain           FobButton = "main"
)

// FobButtonLabels lists the known values. Newer values are kept as they are.
type FobButtonLabels string

const (
	FobButtonLabelsSecurityActions FobButtonLabels = "securityActions"
	FobButtonLabelsPositionHint    FobButtonLabels = "positionHint"
)

// FobFeatureFlags is an API object.
type FobFeatureFlags struct {
	Buttons   []FobButton `json:"buttons"`
	HasKeypad bool        `json:"hasKeypad"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FobFeatureFlags) UnmarshalJSON(data []byte) error {
	type plain FobFeatureFlags
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FobFeatureFlags) MarshalJSON() ([]byte, error) {
	type plain FobFeatureFlags
	return core.EncodeObject(plain(m), m.Extra)
}

// FobKeypadSettings is an API object.
type FobKeypadSettings struct {
	ArmIndicatorBrightness   int64 `json:"armIndicatorBrightness"`
	ArmIndicatorEnabled      bool  `json:"armIndicatorEnabled"`
	ArmIndicatorInterval     int64 `json:"armIndicatorInterval"`
	BeepEnabled              bool  `json:"beepEnabled"`
	BeepVolume               int64 `json:"beepVolume"`
	NightIndicatorBrightness int64 `json:"nightIndicatorBrightness"`
	NightIndicatorEnabled    bool  `json:"nightIndicatorEnabled"`
	NightIndicatorInterval   int64 `json:"nightIndicatorInterval"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FobKeypadSettings) UnmarshalJSON(data []byte) error {
	type plain FobKeypadSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FobKeypadSettings) MarshalJSON() ([]byte, error) {
	type plain FobKeypadSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// FobsPatchRequest is an API object.
type FobsPatchRequest struct {
	Name *string `json:"name,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FobsPatchRequest) UnmarshalJSON(data []byte) error {
	type plain FobsPatchRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FobsPatchRequest) MarshalJSON() ([]byte, error) {
	type plain FobsPatchRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// ForceHighQuality lists the known values. Newer values are kept as they are.
type ForceHighQuality string

const (
	ForceHighQualityTrue  ForceHighQuality = "true"
	ForceHighQualityFalse ForceHighQuality = "false"
)

// GetMetaInfoResponse is an API object.
type GetMetaInfoResponse struct {
	ApplicationVersion string `json:"applicationVersion"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GetMetaInfoResponse) UnmarshalJSON(data []byte) error {
	type plain GetMetaInfoResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GetMetaInfoResponse) MarshalJSON() ([]byte, error) {
	type plain GetMetaInfoResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// GetSubscribeEventsResponse holds one of its variants. Only Raw is set when the type is newer than this SDK.
type GetSubscribeEventsResponse struct {
	EventAdd    *EventAdd
	EventUpdate *EventUpdate
	Raw         json.RawMessage
}

func (m *GetSubscribeEventsResponse) UnmarshalJSON(data []byte) error {
	*m = GetSubscribeEventsResponse{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "add":
		return json.Unmarshal(data, &m.EventAdd)
	case "update":
		return json.Unmarshal(data, &m.EventUpdate)
	}
	return nil
}

func (m GetSubscribeEventsResponse) MarshalJSON() ([]byte, error) {
	switch {
	case m.EventAdd != nil:
		return json.Marshal(m.EventAdd)
	case m.EventUpdate != nil:
		return json.Marshal(m.EventUpdate)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// GlassBreakSettings is an API object.
type GlassBreakSettings struct {
	IsEnabled            *bool    `json:"isEnabled,omitzero"`
	Sensitivity          *float64 `json:"sensitivity,omitzero"`
	SensitivityWhenArmed *float64 `json:"sensitivityWhenArmed,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GlassBreakSettings) UnmarshalJSON(data []byte) error {
	type plain GlassBreakSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GlassBreakSettings) MarshalJSON() ([]byte, error) {
	type plain GlassBreakSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// HdrType lists the known values. Newer values are kept as they are.
type HdrType string

const (
	HdrTypeAuto HdrType = "auto"
	HdrTypeOn   HdrType = "on"
	HdrTypeOff  HdrType = "off"
)

// HumiditySettings is an API object.
type HumiditySettings struct {
	HighThreshold *float64 `json:"highThreshold,omitzero"`
	IsEnabled     *bool    `json:"isEnabled,omitzero"`
	LowThreshold  *float64 `json:"lowThreshold,omitzero"`
	Margin        *float64 `json:"margin,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *HumiditySettings) UnmarshalJSON(data []byte) error {
	type plain HumiditySettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m HumiditySettings) MarshalJSON() ([]byte, error) {
	type plain HumiditySettings
	return core.EncodeObject(plain(m), m.Extra)
}

// LcdMessage holds one of its variants. Only Raw is set when the type is newer than this SDK.
type LcdMessage struct {
	LcdMessageCustomMessage      *LcdMessageCustomMessage
	LcdMessageDoNotDisturb       *LcdMessageDoNotDisturb
	LcdMessageImage              *LcdMessageImage
	LcdMessageLeavePackageAtDoor *LcdMessageLeavePackageAtDoor
	Raw                          json.RawMessage
}

func (m *LcdMessage) UnmarshalJSON(data []byte) error {
	*m = LcdMessage{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "CUSTOM_MESSAGE":
		return json.Unmarshal(data, &m.LcdMessageCustomMessage)
	case "DO_NOT_DISTURB":
		return json.Unmarshal(data, &m.LcdMessageDoNotDisturb)
	case "IMAGE":
		return json.Unmarshal(data, &m.LcdMessageImage)
	case "LEAVE_PACKAGE_AT_DOOR":
		return json.Unmarshal(data, &m.LcdMessageLeavePackageAtDoor)
	}
	return nil
}

func (m LcdMessage) MarshalJSON() ([]byte, error) {
	switch {
	case m.LcdMessageCustomMessage != nil:
		return json.Marshal(m.LcdMessageCustomMessage)
	case m.LcdMessageDoNotDisturb != nil:
		return json.Marshal(m.LcdMessageDoNotDisturb)
	case m.LcdMessageImage != nil:
		return json.Marshal(m.LcdMessageImage)
	case m.LcdMessageLeavePackageAtDoor != nil:
		return json.Marshal(m.LcdMessageLeavePackageAtDoor)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// LcdMessageCustomMessage is an API object.
type LcdMessageCustomMessage struct {
	ResetAt *float64 `json:"resetAt,omitzero"`
	Text    string   `json:"text"`
	Type    string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LcdMessageCustomMessage) UnmarshalJSON(data []byte) error {
	type plain LcdMessageCustomMessage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LcdMessageCustomMessage) MarshalJSON() ([]byte, error) {
	type plain LcdMessageCustomMessage
	if m.Type == "" {
		m.Type = "CUSTOM_MESSAGE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// LcdMessageDoNotDisturb is an API object.
type LcdMessageDoNotDisturb struct {
	ResetAt *float64 `json:"resetAt,omitzero"`
	Type    string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LcdMessageDoNotDisturb) UnmarshalJSON(data []byte) error {
	type plain LcdMessageDoNotDisturb
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LcdMessageDoNotDisturb) MarshalJSON() ([]byte, error) {
	type plain LcdMessageDoNotDisturb
	if m.Type == "" {
		m.Type = "DO_NOT_DISTURB"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// LcdMessageImage is an API object.
type LcdMessageImage struct {
	ResetAt *float64 `json:"resetAt,omitzero"`
	Text    string   `json:"text"`
	Type    string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LcdMessageImage) UnmarshalJSON(data []byte) error {
	type plain LcdMessageImage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LcdMessageImage) MarshalJSON() ([]byte, error) {
	type plain LcdMessageImage
	if m.Type == "" {
		m.Type = "IMAGE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// LcdMessageLeavePackageAtDoor is an API object.
type LcdMessageLeavePackageAtDoor struct {
	ResetAt *float64 `json:"resetAt,omitzero"`
	Type    string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LcdMessageLeavePackageAtDoor) UnmarshalJSON(data []byte) error {
	type plain LcdMessageLeavePackageAtDoor
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LcdMessageLeavePackageAtDoor) MarshalJSON() ([]byte, error) {
	type plain LcdMessageLeavePackageAtDoor
	if m.Type == "" {
		m.Type = "LEAVE_PACKAGE_AT_DOOR"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// LcdMessageUnion is an API object.
type LcdMessageUnion struct {
	ResetAt *float64             `json:"resetAt,omitzero"`
	Text    *string              `json:"text,omitzero"`
	Type    *LcdMessageUnionType `json:"type,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LcdMessageUnion) UnmarshalJSON(data []byte) error {
	type plain LcdMessageUnion
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LcdMessageUnion) MarshalJSON() ([]byte, error) {
	type plain LcdMessageUnion
	return core.EncodeObject(plain(m), m.Extra)
}

// LcdMessageUnionType lists the known values. Newer values are kept as they are.
type LcdMessageUnionType string

const (
	LcdMessageUnionTypeLeavePackageAtDoor LcdMessageUnionType = "LEAVE_PACKAGE_AT_DOOR"
	LcdMessageUnionTypeDoNotDisturb       LcdMessageUnionType = "DO_NOT_DISTURB"
	LcdMessageUnionTypeCustomMessage      LcdMessageUnionType = "CUSTOM_MESSAGE"
	LcdMessageUnionTypeImage              LcdMessageUnionType = "IMAGE"
)

// LeakSettings is an API object.
type LeakSettings struct {
	IsExternalEnabled *bool `json:"isExternalEnabled,omitzero"`
	IsInternalEnabled *bool `json:"isInternalEnabled,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LeakSettings) UnmarshalJSON(data []byte) error {
	type plain LeakSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LeakSettings) MarshalJSON() ([]byte, error) {
	type plain LeakSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// LedSettings is an API object.
type LedSettings struct {
	FloodLed   bool `json:"floodLed"`
	IsEnabled  bool `json:"isEnabled"`
	WelcomeLed bool `json:"welcomeLed"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LedSettings) UnmarshalJSON(data []byte) error {
	type plain LedSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LedSettings) MarshalJSON() ([]byte, error) {
	type plain LedSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// Light is an API object.
type Light struct {
	Camera              *string             `json:"camera,omitzero"`
	Guid                *string             `json:"guid,omitzero"`
	ID                  string              `json:"id"`
	IsDark              bool                `json:"isDark"`
	IsLightForceEnabled bool                `json:"isLightForceEnabled"`
	IsLightOn           bool                `json:"isLightOn"`
	IsPirMotionDetected bool                `json:"isPirMotionDetected"`
	LastMotion          *float64            `json:"lastMotion,omitzero"`
	LightDeviceSettings LightDeviceSettings `json:"lightDeviceSettings"`
	LightModeSettings   LightModeSettings   `json:"lightModeSettings"`
	Mac                 string              `json:"mac"`
	ModelKey            string              `json:"modelKey"`
	Name                *string             `json:"name,omitzero"`
	State               DeviceState         `json:"state"`
	Type                *string             `json:"type,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Light) UnmarshalJSON(data []byte) error {
	type plain Light
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Light) MarshalJSON() ([]byte, error) {
	type plain Light
	if m.ModelKey == "" {
		m.ModelKey = "light"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// LightDeviceSettings is an API object.
type LightDeviceSettings struct {
	IsIndicatorEnabled *bool    `json:"isIndicatorEnabled,omitzero"`
	LedLevel           *float64 `json:"ledLevel,omitzero"`
	PirDuration        *float64 `json:"pirDuration,omitzero"`
	PirSensitivity     *float64 `json:"pirSensitivity,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LightDeviceSettings) UnmarshalJSON(data []byte) error {
	type plain LightDeviceSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LightDeviceSettings) MarshalJSON() ([]byte, error) {
	type plain LightDeviceSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// LightModeSettings is an API object.
type LightModeSettings struct {
	EnableAt *string `json:"enableAt,omitzero"`
	Mode     *string `json:"mode,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LightModeSettings) UnmarshalJSON(data []byte) error {
	type plain LightModeSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LightModeSettings) MarshalJSON() ([]byte, error) {
	type plain LightModeSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// LightMotionEvent is an API object.
type LightMotionEvent struct {
	Device   string  `json:"device"`
	ID       string  `json:"id"`
	ModelKey string  `json:"modelKey"`
	Start    float64 `json:"start"`
	Type     string  `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LightMotionEvent) UnmarshalJSON(data []byte) error {
	type plain LightMotionEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LightMotionEvent) MarshalJSON() ([]byte, error) {
	type plain LightMotionEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "lightMotion"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// LightSettings is an API object.
type LightSettings struct {
	HighThreshold *float64 `json:"highThreshold,omitzero"`
	IsEnabled     *bool    `json:"isEnabled,omitzero"`
	LowThreshold  *float64 `json:"lowThreshold,omitzero"`
	Margin        *float64 `json:"margin,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LightSettings) UnmarshalJSON(data []byte) error {
	type plain LightSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LightSettings) MarshalJSON() ([]byte, error) {
	type plain LightSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// LightsPatchRequest is an API object.
type LightsPatchRequest struct {
	IsLightForceEnabled *bool                `json:"isLightForceEnabled,omitzero"`
	LightDeviceSettings *LightDeviceSettings `json:"lightDeviceSettings,omitzero"`
	LightModeSettings   *LightModeSettings   `json:"lightModeSettings,omitzero"`
	Name                *string              `json:"name,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LightsPatchRequest) UnmarshalJSON(data []byte) error {
	type plain LightsPatchRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LightsPatchRequest) MarshalJSON() ([]byte, error) {
	type plain LightsPatchRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// LinkStation is an API object.
type LinkStation struct {
	AlarmHub    *AlarmHubStatus        `json:"alarmHub,omitzero"`
	Guid        *string                `json:"guid,omitzero"`
	ID          string                 `json:"id"`
	IsAlarmHub  bool                   `json:"isAlarmHub"`
	LastEvent   *float64               `json:"lastEvent,omitzero"`
	LedSettings LinkStationLedSettings `json:"ledSettings"`
	Mac         string                 `json:"mac"`
	ModelKey    string                 `json:"modelKey"`
	Name        *string                `json:"name,omitzero"`
	State       DeviceState            `json:"state"`
	ThreadState LinkStationThreadState `json:"threadState"`
	Type        *string                `json:"type,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LinkStation) UnmarshalJSON(data []byte) error {
	type plain LinkStation
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LinkStation) MarshalJSON() ([]byte, error) {
	type plain LinkStation
	if m.ModelKey == "" {
		m.ModelKey = "linkstation"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// LinkStationLedSettings is an API object.
type LinkStationLedSettings struct {
	IsEnabled bool `json:"isEnabled"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LinkStationLedSettings) UnmarshalJSON(data []byte) error {
	type plain LinkStationLedSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LinkStationLedSettings) MarshalJSON() ([]byte, error) {
	type plain LinkStationLedSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// LinkStationThreadNetwork is an API object.
type LinkStationThreadNetwork struct {
	Channel           *int64                         `json:"channel,omitzero"`
	ErrorReason       *string                        `json:"errorReason,omitzero"`
	ExtendedPanID     *string                        `json:"extendedPanId,omitzero"`
	JoinedDeviceCount int64                          `json:"joinedDeviceCount"`
	LastUpdatedAt     float64                        `json:"lastUpdatedAt"`
	NetworkName       *string                        `json:"networkName,omitzero"`
	PanID             *string                        `json:"panId,omitzero"`
	Role              *LinkStationThreadNetworkRole  `json:"role,omitzero"`
	Status            LinkStationThreadNetworkStatus `json:"status"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LinkStationThreadNetwork) UnmarshalJSON(data []byte) error {
	type plain LinkStationThreadNetwork
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LinkStationThreadNetwork) MarshalJSON() ([]byte, error) {
	type plain LinkStationThreadNetwork
	return core.EncodeObject(plain(m), m.Extra)
}

// LinkStationThreadNetworkRole lists the known values. Newer values are kept as they are.
type LinkStationThreadNetworkRole string

const (
	LinkStationThreadNetworkRoleDisabled LinkStationThreadNetworkRole = "disabled"
	LinkStationThreadNetworkRoleDetached LinkStationThreadNetworkRole = "detached"
	LinkStationThreadNetworkRoleChild    LinkStationThreadNetworkRole = "child"
	LinkStationThreadNetworkRoleRouter   LinkStationThreadNetworkRole = "router"
	LinkStationThreadNetworkRoleLeader   LinkStationThreadNetworkRole = "leader"
)

// LinkStationThreadNetworkStatus lists the known values. Newer values are kept as they are.
type LinkStationThreadNetworkStatus string

const (
	LinkStationThreadNetworkStatusReady LinkStationThreadNetworkStatus = "ready"
	LinkStationThreadNetworkStatusError LinkStationThreadNetworkStatus = "error"
)

// LinkStationThreadState is an API object.
type LinkStationThreadState struct {
	Network *LinkStationThreadNetwork `json:"network,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LinkStationThreadState) UnmarshalJSON(data []byte) error {
	type plain LinkStationThreadState
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LinkStationThreadState) MarshalJSON() ([]byte, error) {
	type plain LinkStationThreadState
	return core.EncodeObject(plain(m), m.Extra)
}

// LinkStationsPatchRequest is an API object.
type LinkStationsPatchRequest struct {
	Name *string `json:"name,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LinkStationsPatchRequest) UnmarshalJSON(data []byte) error {
	type plain LinkStationsPatchRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LinkStationsPatchRequest) MarshalJSON() ([]byte, error) {
	type plain LinkStationsPatchRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// Liveview is an API object.
type Liveview struct {
	ID        string         `json:"id"`
	IsDefault bool           `json:"isDefault"`
	IsGlobal  bool           `json:"isGlobal"`
	Layout    float64        `json:"layout"`
	ModelKey  string         `json:"modelKey"`
	Name      string         `json:"name"`
	Owner     string         `json:"owner"`
	Slots     []LiveviewSlot `json:"slots"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Liveview) UnmarshalJSON(data []byte) error {
	type plain Liveview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Liveview) MarshalJSON() ([]byte, error) {
	type plain Liveview
	if m.ModelKey == "" {
		m.ModelKey = "liveview"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// LiveviewSlot is an API object.
type LiveviewSlot struct {
	Cameras       []string              `json:"cameras"`
	CycleInterval float64               `json:"cycleInterval"`
	CycleMode     LiveviewSlotCycleMode `json:"cycleMode"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LiveviewSlot) UnmarshalJSON(data []byte) error {
	type plain LiveviewSlot
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LiveviewSlot) MarshalJSON() ([]byte, error) {
	type plain LiveviewSlot
	return core.EncodeObject(plain(m), m.Extra)
}

// LiveviewSlotCycleMode lists the known values. Newer values are kept as they are.
type LiveviewSlotCycleMode string

const (
	LiveviewSlotCycleModeMotion LiveviewSlotCycleMode = "motion"
	LiveviewSlotCycleModeTime   LiveviewSlotCycleMode = "time"
)

// ModelUpdateEvent is an API object.
type ModelUpdateEvent struct {
	Item json.RawMessage `json:"item,omitzero"`
	Type string          `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ModelUpdateEvent) UnmarshalJSON(data []byte) error {
	type plain ModelUpdateEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ModelUpdateEvent) MarshalJSON() ([]byte, error) {
	type plain ModelUpdateEvent
	return core.EncodeObject(plain(m), m.Extra)
}

// MotionSettings is an API object.
type MotionSettings struct {
	IsEnabled            *bool    `json:"isEnabled,omitzero"`
	Sensitivity          *float64 `json:"sensitivity,omitzero"`
	SensitivityWhenArmed *float64 `json:"sensitivityWhenArmed,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *MotionSettings) UnmarshalJSON(data []byte) error {
	type plain MotionSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m MotionSettings) MarshalJSON() ([]byte, error) {
	type plain MotionSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// NfcCardScannedEvent is an API object.
type NfcCardScannedEvent struct {
	Device   string      `json:"device"`
	End      *float64    `json:"end,omitzero"`
	ID       string      `json:"id"`
	Metadata NfcMetadata `json:"metadata"`
	ModelKey string      `json:"modelKey"`
	Start    float64     `json:"start"`
	Type     string      `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *NfcCardScannedEvent) UnmarshalJSON(data []byte) error {
	type plain NfcCardScannedEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m NfcCardScannedEvent) MarshalJSON() ([]byte, error) {
	type plain NfcCardScannedEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "nfcCardScanned"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// NfcMetadata is an API object.
type NfcMetadata struct {
	Nfc NfcMetadataNfc `json:"nfc"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *NfcMetadata) UnmarshalJSON(data []byte) error {
	type plain NfcMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m NfcMetadata) MarshalJSON() ([]byte, error) {
	type plain NfcMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// NfcMetadataNfc is an API object.
type NfcMetadataNfc struct {
	UlpID *string `json:"ulpId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *NfcMetadataNfc) UnmarshalJSON(data []byte) error {
	type plain NfcMetadataNfc
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m NfcMetadataNfc) MarshalJSON() ([]byte, error) {
	type plain NfcMetadataNfc
	return core.EncodeObject(plain(m), m.Extra)
}

// Nvr is an API object.
type Nvr struct {
	ArmMode          NvrArmMode       `json:"armMode"`
	DoorbellSettings DoorbellSettings `json:"doorbellSettings"`
	FeatureFlags     NvrFeatureFlags  `json:"featureFlags"`
	Guid             *string          `json:"guid,omitzero"`
	ID               string           `json:"id"`
	Mac              string           `json:"mac"`
	ModelKey         string           `json:"modelKey"`
	Name             *string          `json:"name,omitzero"`
	Type             string           `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Nvr) UnmarshalJSON(data []byte) error {
	type plain Nvr
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Nvr) MarshalJSON() ([]byte, error) {
	type plain Nvr
	if m.ModelKey == "" {
		m.ModelKey = "nvr"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// NvrArmMode is an API object.
type NvrArmMode struct {
	ArmProfileID         *string          `json:"armProfileId,omitzero"`
	ArmedAt              *float64         `json:"armedAt,omitzero"`
	BreachDetectedAt     *float64         `json:"breachDetectedAt,omitzero"`
	BreachEventCount     float64          `json:"breachEventCount"`
	BreachEventID        *string          `json:"breachEventId,omitzero"`
	BreachTriggerEventID *string          `json:"breachTriggerEventId,omitzero"`
	Status               NvrArmModeStatus `json:"status"`
	WillBeArmedAt        *float64         `json:"willBeArmedAt,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *NvrArmMode) UnmarshalJSON(data []byte) error {
	type plain NvrArmMode
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m NvrArmMode) MarshalJSON() ([]byte, error) {
	type plain NvrArmMode
	return core.EncodeObject(plain(m), m.Extra)
}

// NvrArmModeStatus lists the known values. Newer values are kept as they are.
type NvrArmModeStatus string

const (
	NvrArmModeStatusArming   NvrArmModeStatus = "arming"
	NvrArmModeStatusArmed    NvrArmModeStatus = "armed"
	NvrArmModeStatusBreach   NvrArmModeStatus = "breach"
	NvrArmModeStatusDisabled NvrArmModeStatus = "disabled"
)

// NvrFeatureFlags is an API object.
type NvrFeatureFlags struct {
	UseExternalAlarmManager bool `json:"useExternalAlarmManager"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *NvrFeatureFlags) UnmarshalJSON(data []byte) error {
	type plain NvrFeatureFlags
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m NvrFeatureFlags) MarshalJSON() ([]byte, error) {
	type plain NvrFeatureFlags
	return core.EncodeObject(plain(m), m.Extra)
}

// ObjectType lists the known values. Newer values are kept as they are.
type ObjectType string

const (
	ObjectTypePerson       ObjectType = "person"
	ObjectTypeVehicle      ObjectType = "vehicle"
	ObjectTypePackage      ObjectType = "package"
	ObjectTypeLicensePlate ObjectType = "licensePlate"
	ObjectTypeFace         ObjectType = "face"
	ObjectTypeAnimal       ObjectType = "animal"
)

// OsdOverlayLocation lists the known values. Newer values are kept as they are.
type OsdOverlayLocation string

const (
	OsdOverlayLocationTopLeft      OsdOverlayLocation = "topLeft"
	OsdOverlayLocationTopMiddle    OsdOverlayLocation = "topMiddle"
	OsdOverlayLocationTopRight     OsdOverlayLocation = "topRight"
	OsdOverlayLocationBottomLeft   OsdOverlayLocation = "bottomLeft"
	OsdOverlayLocationBottomMiddle OsdOverlayLocation = "bottomMiddle"
	OsdOverlayLocationBottomRight  OsdOverlayLocation = "bottomRight"
)

// OsdSettings is an API object.
type OsdSettings struct {
	IsDateEnabled   bool               `json:"isDateEnabled"`
	IsDebugEnabled  bool               `json:"isDebugEnabled"`
	IsLogoEnabled   bool               `json:"isLogoEnabled"`
	IsNameEnabled   bool               `json:"isNameEnabled"`
	OverlayLocation OsdOverlayLocation `json:"overlayLocation"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *OsdSettings) UnmarshalJSON(data []byte) error {
	type plain OsdSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m OsdSettings) MarshalJSON() ([]byte, error) {
	type plain OsdSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// PosTransactionRequest is an API object.
type PosTransactionRequest struct {
	Amount       float64                         `json:"amount"`
	Currency     *string                         `json:"currency,omitzero"`
	ExternalID   string                          `json:"externalId"`
	LineItems    []PosTransactionRequestLineItem `json:"lineItems,omitzero"`
	Location     *PosTransactionRequestLocation  `json:"location,omitzero"`
	PaymentTypes []string                        `json:"paymentTypes,omitzero"`
	Timestamp    *int64                          `json:"timestamp,omitzero"`
	Type         PosTransactionRequestType       `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *PosTransactionRequest) UnmarshalJSON(data []byte) error {
	type plain PosTransactionRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m PosTransactionRequest) MarshalJSON() ([]byte, error) {
	type plain PosTransactionRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// PosTransactionRequestLineItem is an API object.
type PosTransactionRequestLineItem struct {
	Quantity int64  `json:"quantity"`
	Title    string `json:"title"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *PosTransactionRequestLineItem) UnmarshalJSON(data []byte) error {
	type plain PosTransactionRequestLineItem
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m PosTransactionRequestLineItem) MarshalJSON() ([]byte, error) {
	type plain PosTransactionRequestLineItem
	return core.EncodeObject(plain(m), m.Extra)
}

// PosTransactionRequestLocation is an API object.
type PosTransactionRequestLocation struct {
	ID   string  `json:"id"`
	Name *string `json:"name,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *PosTransactionRequestLocation) UnmarshalJSON(data []byte) error {
	type plain PosTransactionRequestLocation
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m PosTransactionRequestLocation) MarshalJSON() ([]byte, error) {
	type plain PosTransactionRequestLocation
	return core.EncodeObject(plain(m), m.Extra)
}

// PosTransactionRequestType lists the known values. Newer values are kept as they are.
type PosTransactionRequestType string

const (
	PosTransactionRequestTypeSale   PosTransactionRequestType = "sale"
	PosTransactionRequestTypeRefund PosTransactionRequestType = "refund"
)

// PosTransactionResponse is an API object.
type PosTransactionResponse struct {
	Created bool    `json:"created"`
	EventID *string `json:"eventId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *PosTransactionResponse) UnmarshalJSON(data []byte) error {
	type plain PosTransactionResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m PosTransactionResponse) MarshalJSON() ([]byte, error) {
	type plain PosTransactionResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// Relay is an API object.
type Relay struct {
	Guid                    *string                 `json:"guid,omitzero"`
	ID                      string                  `json:"id"`
	Inputs                  []RelayInput            `json:"inputs"`
	LedSettings             RelayLedSettings        `json:"ledSettings"`
	Mac                     string                  `json:"mac"`
	ModelKey                string                  `json:"modelKey"`
	Name                    *string                 `json:"name,omitzero"`
	Outputs                 []RelayOutput           `json:"outputs"`
	State                   DeviceState             `json:"state"`
	Type                    *string                 `json:"type,omitzero"`
	WirelessConnectionState WirelessConnectionState `json:"wirelessConnectionState"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Relay) UnmarshalJSON(data []byte) error {
	type plain Relay
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Relay) MarshalJSON() ([]byte, error) {
	type plain Relay
	if m.ModelKey == "" {
		m.ModelKey = "relay"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// RelayInput is an API object.
type RelayInput struct {
	ActionOutputID *float64                 `json:"actionOutputId,omitzero"`
	ActionTrigger  *RelayInputActionTrigger `json:"actionTrigger,omitzero"`
	ActionType     *RelayInputActionType    `json:"actionType,omitzero"`
	ID             float64                  `json:"id"`
	Name           *string                  `json:"name,omitzero"`
	State          *RelayInputState         `json:"state,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RelayInput) UnmarshalJSON(data []byte) error {
	type plain RelayInput
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RelayInput) MarshalJSON() ([]byte, error) {
	type plain RelayInput
	return core.EncodeObject(plain(m), m.Extra)
}

// RelayInputActionTrigger lists the known values. Newer values are kept as they are.
type RelayInputActionTrigger string

const (
	RelayInputActionTriggerSwitchedOn  RelayInputActionTrigger = "switchedOn"
	RelayInputActionTriggerSwitchedOff RelayInputActionTrigger = "switchedOff"
)

// RelayInputActionType lists the known values. Newer values are kept as they are.
type RelayInputActionType string

const (
	RelayInputActionTypeSetOutputOn  RelayInputActionType = "setOutputOn"
	RelayInputActionTypeSetOutputOff RelayInputActionType = "setOutputOff"
	RelayInputActionTypeToggleOutput RelayInputActionType = "toggleOutput"
	RelayInputActionTypeFollowInput  RelayInputActionType = "followInput"
)

// RelayInputChangedEvent is an API object.
type RelayInputChangedEvent struct {
	Device   string                         `json:"device"`
	End      *float64                       `json:"end,omitzero"`
	ID       string                         `json:"id"`
	Metadata RelayInputChangedEventMetadata `json:"metadata"`
	ModelKey string                         `json:"modelKey"`
	Start    float64                        `json:"start"`
	Type     string                         `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RelayInputChangedEvent) UnmarshalJSON(data []byte) error {
	type plain RelayInputChangedEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RelayInputChangedEvent) MarshalJSON() ([]byte, error) {
	type plain RelayInputChangedEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "relayInputChanged"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// RelayInputChangedEventMetadata is an API object.
type RelayInputChangedEventMetadata struct {
	InputChannel RelayInputChangedEventMetadataInputChannel `json:"inputChannel"`
	InputState   RelayInputChangedEventMetadataInputState   `json:"inputState"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RelayInputChangedEventMetadata) UnmarshalJSON(data []byte) error {
	type plain RelayInputChangedEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RelayInputChangedEventMetadata) MarshalJSON() ([]byte, error) {
	type plain RelayInputChangedEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// RelayInputChangedEventMetadataInputChannel is an API object.
type RelayInputChangedEventMetadataInputChannel struct {
	Text string `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RelayInputChangedEventMetadataInputChannel) UnmarshalJSON(data []byte) error {
	type plain RelayInputChangedEventMetadataInputChannel
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RelayInputChangedEventMetadataInputChannel) MarshalJSON() ([]byte, error) {
	type plain RelayInputChangedEventMetadataInputChannel
	return core.EncodeObject(plain(m), m.Extra)
}

// RelayInputChangedEventMetadataInputState is an API object.
type RelayInputChangedEventMetadataInputState struct {
	Text RelayInputChangedEventMetadataInputStateText `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RelayInputChangedEventMetadataInputState) UnmarshalJSON(data []byte) error {
	type plain RelayInputChangedEventMetadataInputState
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RelayInputChangedEventMetadataInputState) MarshalJSON() ([]byte, error) {
	type plain RelayInputChangedEventMetadataInputState
	return core.EncodeObject(plain(m), m.Extra)
}

// RelayInputChangedEventMetadataInputStateText lists the known values. Newer values are kept as they are.
type RelayInputChangedEventMetadataInputStateText string

const (
	RelayInputChangedEventMetadataInputStateTextCircuitClosed RelayInputChangedEventMetadataInputStateText = "circuitClosed"
	RelayInputChangedEventMetadataInputStateTextCircuitOpen   RelayInputChangedEventMetadataInputStateText = "circuitOpen"
)

// RelayInputState lists the known values. Newer values are kept as they are.
type RelayInputState string

const (
	RelayInputStateOn  RelayInputState = "on"
	RelayInputStateOff RelayInputState = "off"
)

// RelayLedSettings is an API object.
type RelayLedSettings struct {
	IsEnabled bool `json:"isEnabled"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RelayLedSettings) UnmarshalJSON(data []byte) error {
	type plain RelayLedSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RelayLedSettings) MarshalJSON() ([]byte, error) {
	type plain RelayLedSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// RelayOutput is an API object.
type RelayOutput struct {
	Delay         *float64               `json:"delay,omitzero"`
	ID            float64                `json:"id"`
	Name          *string                `json:"name,omitzero"`
	PulseDuration *float64               `json:"pulseDuration,omitzero"`
	RebootState   RelayOutputRebootState `json:"rebootState"`
	State         *RelayOutputState      `json:"state,omitzero"`
	Type          *RelayOutputType       `json:"type,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RelayOutput) UnmarshalJSON(data []byte) error {
	type plain RelayOutput
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RelayOutput) MarshalJSON() ([]byte, error) {
	type plain RelayOutput
	return core.EncodeObject(plain(m), m.Extra)
}

// RelayOutputRebootState lists the known values. Newer values are kept as they are.
type RelayOutputRebootState string

const (
	RelayOutputRebootStateRestore RelayOutputRebootState = "restore"
	RelayOutputRebootStateOn      RelayOutputRebootState = "on"
	RelayOutputRebootStateOff     RelayOutputRebootState = "off"
)

// RelayOutputState lists the known values. Newer values are kept as they are.
type RelayOutputState string

const (
	RelayOutputStateOn     RelayOutputState = "on"
	RelayOutputStateOff    RelayOutputState = "off"
	RelayOutputStateOffOtp RelayOutputState = "offOtp"
)

// RelayOutputType lists the known values. Newer values are kept as they are.
type RelayOutputType string

const (
	RelayOutputTypeGarageDoor RelayOutputType = "garageDoor"
	RelayOutputTypeGate       RelayOutputType = "gate"
	RelayOutputTypeValve      RelayOutputType = "valve"
	RelayOutputTypeSiren      RelayOutputType = "siren"
	RelayOutputTypeCustom     RelayOutputType = "custom"
)

// RelaysActivateOutputRequest is an API object.
type RelaysActivateOutputRequest struct {
	PulseDuration *int64                            `json:"pulseDuration,omitzero"`
	State         *RelaysActivateOutputRequestState `json:"state,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RelaysActivateOutputRequest) UnmarshalJSON(data []byte) error {
	type plain RelaysActivateOutputRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RelaysActivateOutputRequest) MarshalJSON() ([]byte, error) {
	type plain RelaysActivateOutputRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// RelaysActivateOutputRequestState lists the known values. Newer values are kept as they are.
type RelaysActivateOutputRequestState string

const (
	RelaysActivateOutputRequestStateOn  RelaysActivateOutputRequestState = "on"
	RelaysActivateOutputRequestStateOff RelaysActivateOutputRequestState = "off"
)

// RelaysPatchRequest is an API object.
type RelaysPatchRequest struct {
	LedSettings *RelaysPatchRequestLedSettings `json:"ledSettings,omitzero"`
	Name        *string                        `json:"name,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RelaysPatchRequest) UnmarshalJSON(data []byte) error {
	type plain RelaysPatchRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RelaysPatchRequest) MarshalJSON() ([]byte, error) {
	type plain RelaysPatchRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// RelaysPatchRequestLedSettings is an API object.
type RelaysPatchRequestLedSettings struct {
	IsEnabled *bool `json:"isEnabled,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RelaysPatchRequestLedSettings) UnmarshalJSON(data []byte) error {
	type plain RelaysPatchRequestLedSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RelaysPatchRequestLedSettings) MarshalJSON() ([]byte, error) {
	type plain RelaysPatchRequestLedSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// RingEvent is an API object.
type RingEvent struct {
	Device   string   `json:"device"`
	End      *float64 `json:"end,omitzero"`
	ID       string   `json:"id"`
	ModelKey string   `json:"modelKey"`
	Start    float64  `json:"start"`
	Type     string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RingEvent) UnmarshalJSON(data []byte) error {
	type plain RingEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RingEvent) MarshalJSON() ([]byte, error) {
	type plain RingEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "ring"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// RingSettings is an API object.
type RingSettings struct {
	CameraID    string  `json:"cameraId"`
	RepeatTimes float64 `json:"repeatTimes"`
	RingtoneID  string  `json:"ringtoneId"`
	Volume      float64 `json:"volume"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RingSettings) UnmarshalJSON(data []byte) error {
	type plain RingSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RingSettings) MarshalJSON() ([]byte, error) {
	type plain RingSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// Sensor is an API object.
type Sensor struct {
	AlarmSettings                 AlarmSettings           `json:"alarmSettings"`
	AlarmTriggeredAt              *float64                `json:"alarmTriggeredAt,omitzero"`
	ArmProfileIDs                 []string                `json:"armProfileIds,omitzero"`
	BatteryStatus                 BatteryStatus           `json:"batteryStatus"`
	ExternalLeakDetectedAt        *float64                `json:"externalLeakDetectedAt,omitzero"`
	FeatureFlags                  *SensorFeatureFlags     `json:"featureFlags,omitzero"`
	GlassBreakSettings            GlassBreakSettings      `json:"glassBreakSettings"`
	Guid                          *string                 `json:"guid,omitzero"`
	HasCustomSensitivityWhenArmed bool                    `json:"hasCustomSensitivityWhenArmed"`
	HumiditySettings              HumiditySettings        `json:"humiditySettings"`
	ID                            string                  `json:"id"`
	IsMotionDetected              bool                    `json:"isMotionDetected"`
	IsMountedIncorrectly          *bool                   `json:"isMountedIncorrectly,omitzero"`
	IsOpened                      *bool                   `json:"isOpened,omitzero"`
	LeakDetectedAt                *float64                `json:"leakDetectedAt,omitzero"`
	LeakSettings                  LeakSettings            `json:"leakSettings"`
	LightSettings                 LightSettings           `json:"lightSettings"`
	Mac                           string                  `json:"mac"`
	ModelKey                      string                  `json:"modelKey"`
	MotionDetectedAt              *float64                `json:"motionDetectedAt,omitzero"`
	MotionSettings                MotionSettings          `json:"motionSettings"`
	MountType                     SensorMountType         `json:"mountType"`
	Name                          *string                 `json:"name,omitzero"`
	OpenStatusChangedAt           *float64                `json:"openStatusChangedAt,omitzero"`
	ScheduleMode                  SensorScheduleMode      `json:"scheduleMode"`
	State                         DeviceState             `json:"state"`
	Stats                         SensorStats             `json:"stats"`
	TamperingDetectedAt           *float64                `json:"tamperingDetectedAt,omitzero"`
	TemperatureSettings           TemperatureSettings     `json:"temperatureSettings"`
	Type                          *string                 `json:"type,omitzero"`
	WirelessConnectionState       WirelessConnectionState `json:"wirelessConnectionState"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Sensor) UnmarshalJSON(data []byte) error {
	type plain Sensor
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Sensor) MarshalJSON() ([]byte, error) {
	type plain Sensor
	if m.ModelKey == "" {
		m.ModelKey = "sensor"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorAlarmEvent is an API object.
type SensorAlarmEvent struct {
	Device   string                   `json:"device"`
	End      *float64                 `json:"end,omitzero"`
	ID       string                   `json:"id"`
	Metadata SensorAlarmEventMetadata `json:"metadata"`
	ModelKey string                   `json:"modelKey"`
	Start    float64                  `json:"start"`
	Type     string                   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorAlarmEvent) UnmarshalJSON(data []byte) error {
	type plain SensorAlarmEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorAlarmEvent) MarshalJSON() ([]byte, error) {
	type plain SensorAlarmEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorAlarm"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorAlarmEventMetadata is an API object.
type SensorAlarmEventMetadata struct {
	AlarmType SensorAlarmEventMetadataAlarmType `json:"alarmType"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorAlarmEventMetadata) UnmarshalJSON(data []byte) error {
	type plain SensorAlarmEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorAlarmEventMetadata) MarshalJSON() ([]byte, error) {
	type plain SensorAlarmEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorAlarmEventMetadataAlarmType is an API object.
type SensorAlarmEventMetadataAlarmType struct {
	Text SensorAlarmEventMetadataAlarmTypeText `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorAlarmEventMetadataAlarmType) UnmarshalJSON(data []byte) error {
	type plain SensorAlarmEventMetadataAlarmType
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorAlarmEventMetadataAlarmType) MarshalJSON() ([]byte, error) {
	type plain SensorAlarmEventMetadataAlarmType
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorAlarmEventMetadataAlarmTypeText lists the known values. Newer values are kept as they are.
type SensorAlarmEventMetadataAlarmTypeText string

const (
	SensorAlarmEventMetadataAlarmTypeTextSmoke             SensorAlarmEventMetadataAlarmTypeText = "smoke"
	SensorAlarmEventMetadataAlarmTypeTextCo                SensorAlarmEventMetadataAlarmTypeText = "CO"
	SensorAlarmEventMetadataAlarmTypeTextGlassBreak        SensorAlarmEventMetadataAlarmTypeText = "glassBreak"
	SensorAlarmEventMetadataAlarmTypeTextSensorButtonPress SensorAlarmEventMetadataAlarmTypeText = "sensorButtonPress"
	SensorAlarmEventMetadataAlarmTypeTextTamper            SensorAlarmEventMetadataAlarmTypeText = "tamper"
	SensorAlarmEventMetadataAlarmTypeTextShort             SensorAlarmEventMetadataAlarmTypeText = "short"
	SensorAlarmEventMetadataAlarmTypeTextCut               SensorAlarmEventMetadataAlarmTypeText = "cut"
)

// SensorBatteryLowEvent is an API object.
type SensorBatteryLowEvent struct {
	Device   string                        `json:"device"`
	End      *float64                      `json:"end,omitzero"`
	ID       string                        `json:"id"`
	Metadata SensorBatteryLowEventMetadata `json:"metadata"`
	ModelKey string                        `json:"modelKey"`
	Start    float64                       `json:"start"`
	Type     string                        `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorBatteryLowEvent) UnmarshalJSON(data []byte) error {
	type plain SensorBatteryLowEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorBatteryLowEvent) MarshalJSON() ([]byte, error) {
	type plain SensorBatteryLowEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorBatteryLow"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorBatteryLowEventMetadata is an API object.
type SensorBatteryLowEventMetadata struct {
	SensorBatteryPercentage SensorBatteryLowEventMetadataSensorBatteryPercentage `json:"sensorBatteryPercentage"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorBatteryLowEventMetadata) UnmarshalJSON(data []byte) error {
	type plain SensorBatteryLowEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorBatteryLowEventMetadata) MarshalJSON() ([]byte, error) {
	type plain SensorBatteryLowEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorBatteryLowEventMetadataSensorBatteryPercentage is an API object.
type SensorBatteryLowEventMetadataSensorBatteryPercentage struct {
	Number float64 `json:"number"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorBatteryLowEventMetadataSensorBatteryPercentage) UnmarshalJSON(data []byte) error {
	type plain SensorBatteryLowEventMetadataSensorBatteryPercentage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorBatteryLowEventMetadataSensorBatteryPercentage) MarshalJSON() ([]byte, error) {
	type plain SensorBatteryLowEventMetadataSensorBatteryPercentage
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorButtonPressedEvent is an API object.
type SensorButtonPressedEvent struct {
	Device   string                           `json:"device"`
	End      *float64                         `json:"end,omitzero"`
	ID       string                           `json:"id"`
	Metadata SensorButtonPressedEventMetadata `json:"metadata"`
	ModelKey string                           `json:"modelKey"`
	Start    float64                          `json:"start"`
	Type     string                           `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorButtonPressedEvent) UnmarshalJSON(data []byte) error {
	type plain SensorButtonPressedEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorButtonPressedEvent) MarshalJSON() ([]byte, error) {
	type plain SensorButtonPressedEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorButtonPressed"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorButtonPressedEventMetadata is an API object.
type SensorButtonPressedEventMetadata struct {
	Button SensorButtonPressedEventMetadataButton `json:"button"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorButtonPressedEventMetadata) UnmarshalJSON(data []byte) error {
	type plain SensorButtonPressedEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorButtonPressedEventMetadata) MarshalJSON() ([]byte, error) {
	type plain SensorButtonPressedEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorButtonPressedEventMetadataButton is an API object.
type SensorButtonPressedEventMetadataButton struct {
	Text SensorButtonPressedEventMetadataButtonText `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorButtonPressedEventMetadataButton) UnmarshalJSON(data []byte) error {
	type plain SensorButtonPressedEventMetadataButton
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorButtonPressedEventMetadataButton) MarshalJSON() ([]byte, error) {
	type plain SensorButtonPressedEventMetadataButton
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorButtonPressedEventMetadataButtonText lists the known values. Newer values are kept as they are.
type SensorButtonPressedEventMetadataButtonText string

const (
	SensorButtonPressedEventMetadataButtonTextFunction       SensorButtonPressedEventMetadataButtonText = "function"
	SensorButtonPressedEventMetadataButtonTextAlarmHubButton SensorButtonPressedEventMetadataButtonText = "alarmHubButton"
	SensorButtonPressedEventMetadataButtonTextArm            SensorButtonPressedEventMetadataButtonText = "arm"
	SensorButtonPressedEventMetadataButtonTextDisarm         SensorButtonPressedEventMetadataButtonText = "disarm"
	SensorButtonPressedEventMetadataButtonTextNight          SensorButtonPressedEventMetadataButtonText = "night"
	SensorButtonPressedEventMetadataButtonTextPanic          SensorButtonPressedEventMetadataButtonText = "panic"
	SensorButtonPressedEventMetadataButtonTextLeft           SensorButtonPressedEventMetadataButtonText = "left"
	SensorButtonPressedEventMetadataButtonTextRight          SensorButtonPressedEventMetadataButtonText = "right"
	SensorButtonPressedEventMetadataButtonTextInput1         SensorButtonPressedEventMetadataButtonText = "input1"
	SensorButtonPressedEventMetadataButtonTextInput2         SensorButtonPressedEventMetadataButtonText = "input2"
	SensorButtonPressedEventMetadataButtonTextMain           SensorButtonPressedEventMetadataButtonText = "main"
)

// SensorClosedEvent is an API object.
type SensorClosedEvent struct {
	Device   string                    `json:"device"`
	End      *float64                  `json:"end,omitzero"`
	ID       string                    `json:"id"`
	Metadata SensorClosedEventMetadata `json:"metadata"`
	ModelKey string                    `json:"modelKey"`
	Start    float64                   `json:"start"`
	Type     string                    `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorClosedEvent) UnmarshalJSON(data []byte) error {
	type plain SensorClosedEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorClosedEvent) MarshalJSON() ([]byte, error) {
	type plain SensorClosedEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorClosed"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorClosedEventMetadata is an API object.
type SensorClosedEventMetadata struct {
	SensorMountType SensorClosedEventMetadataSensorMountType `json:"sensorMountType"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorClosedEventMetadata) UnmarshalJSON(data []byte) error {
	type plain SensorClosedEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorClosedEventMetadata) MarshalJSON() ([]byte, error) {
	type plain SensorClosedEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorClosedEventMetadataSensorMountType is an API object.
type SensorClosedEventMetadataSensorMountType struct {
	Text SensorMountType `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorClosedEventMetadataSensorMountType) UnmarshalJSON(data []byte) error {
	type plain SensorClosedEventMetadataSensorMountType
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorClosedEventMetadataSensorMountType) MarshalJSON() ([]byte, error) {
	type plain SensorClosedEventMetadataSensorMountType
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorCoFaultEvent is an API object.
type SensorCoFaultEvent struct {
	Device   string   `json:"device"`
	End      *float64 `json:"end,omitzero"`
	ID       string   `json:"id"`
	ModelKey string   `json:"modelKey"`
	Start    float64  `json:"start"`
	Type     string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorCoFaultEvent) UnmarshalJSON(data []byte) error {
	type plain SensorCoFaultEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorCoFaultEvent) MarshalJSON() ([]byte, error) {
	type plain SensorCoFaultEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorCoFault"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorExtremeValueEvent is an API object.
type SensorExtremeValueEvent struct {
	Device   string                          `json:"device"`
	End      *float64                        `json:"end,omitzero"`
	ID       string                          `json:"id"`
	Metadata SensorExtremeValueEventMetadata `json:"metadata"`
	ModelKey string                          `json:"modelKey"`
	Start    float64                         `json:"start"`
	Type     string                          `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorExtremeValueEvent) UnmarshalJSON(data []byte) error {
	type plain SensorExtremeValueEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorExtremeValueEvent) MarshalJSON() ([]byte, error) {
	type plain SensorExtremeValueEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorExtremeValues"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorExtremeValueEventMetadata is an API object.
type SensorExtremeValueEventMetadata struct {
	SensorType  SensorExtremeValueEventMetadataSensorType  `json:"sensorType"`
	SensorValue SensorExtremeValueEventMetadataSensorValue `json:"sensorValue"`
	Status      SensorExtremeValueEventMetadataStatus      `json:"status"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorExtremeValueEventMetadata) UnmarshalJSON(data []byte) error {
	type plain SensorExtremeValueEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorExtremeValueEventMetadata) MarshalJSON() ([]byte, error) {
	type plain SensorExtremeValueEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorExtremeValueEventMetadataSensorType is an API object.
type SensorExtremeValueEventMetadataSensorType struct {
	Text SensorExtremeValueEventMetadataSensorTypeText `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorExtremeValueEventMetadataSensorType) UnmarshalJSON(data []byte) error {
	type plain SensorExtremeValueEventMetadataSensorType
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorExtremeValueEventMetadataSensorType) MarshalJSON() ([]byte, error) {
	type plain SensorExtremeValueEventMetadataSensorType
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorExtremeValueEventMetadataSensorTypeText lists the known values. Newer values are kept as they are.
type SensorExtremeValueEventMetadataSensorTypeText string

const (
	SensorExtremeValueEventMetadataSensorTypeTextTemperature SensorExtremeValueEventMetadataSensorTypeText = "temperature"
	SensorExtremeValueEventMetadataSensorTypeTextLight       SensorExtremeValueEventMetadataSensorTypeText = "light"
	SensorExtremeValueEventMetadataSensorTypeTextHumidity    SensorExtremeValueEventMetadataSensorTypeText = "humidity"
	SensorExtremeValueEventMetadataSensorTypeTextAqi         SensorExtremeValueEventMetadataSensorTypeText = "aqi"
	SensorExtremeValueEventMetadataSensorTypeTextVape        SensorExtremeValueEventMetadataSensorTypeText = "vape"
	SensorExtremeValueEventMetadataSensorTypeTextTvoc        SensorExtremeValueEventMetadataSensorTypeText = "tvoc"
	SensorExtremeValueEventMetadataSensorTypeTextPm1P0       SensorExtremeValueEventMetadataSensorTypeText = "pm1p0"
	SensorExtremeValueEventMetadataSensorTypeTextPm2P5       SensorExtremeValueEventMetadataSensorTypeText = "pm2p5"
	SensorExtremeValueEventMetadataSensorTypeTextPm4P0       SensorExtremeValueEventMetadataSensorTypeText = "pm4p0"
	SensorExtremeValueEventMetadataSensorTypeTextPm10P0      SensorExtremeValueEventMetadataSensorTypeText = "pm10p0"
	SensorExtremeValueEventMetadataSensorTypeTextNox         SensorExtremeValueEventMetadataSensorTypeText = "nox"
	SensorExtremeValueEventMetadataSensorTypeTextCo2         SensorExtremeValueEventMetadataSensorTypeText = "co2"
	SensorExtremeValueEventMetadataSensorTypeTextVoc         SensorExtremeValueEventMetadataSensorTypeText = "voc"
)

// SensorExtremeValueEventMetadataSensorValue is an API object.
type SensorExtremeValueEventMetadataSensorValue struct {
	Text float64 `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorExtremeValueEventMetadataSensorValue) UnmarshalJSON(data []byte) error {
	type plain SensorExtremeValueEventMetadataSensorValue
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorExtremeValueEventMetadataSensorValue) MarshalJSON() ([]byte, error) {
	type plain SensorExtremeValueEventMetadataSensorValue
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorExtremeValueEventMetadataStatus is an API object.
type SensorExtremeValueEventMetadataStatus struct {
	Text SensorStatus `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorExtremeValueEventMetadataStatus) UnmarshalJSON(data []byte) error {
	type plain SensorExtremeValueEventMetadataStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorExtremeValueEventMetadataStatus) MarshalJSON() ([]byte, error) {
	type plain SensorExtremeValueEventMetadataStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorFeatureFlags is an API object.
type SensorFeatureFlags struct {
	Humidity    *SensorIntegrationFeatureCapability `json:"humidity,omitzero"`
	Light       *SensorIntegrationFeatureCapability `json:"light,omitzero"`
	Motion      *SensorIntegrationFeatureCapability `json:"motion,omitzero"`
	Open        *SensorIntegrationFeatureCapability `json:"open,omitzero"`
	Smoke       *SensorIntegrationFeatureCapability `json:"smoke,omitzero"`
	Tamper      *SensorIntegrationFeatureCapability `json:"tamper,omitzero"`
	Temperature *SensorIntegrationFeatureCapability `json:"temperature,omitzero"`
	WaterLeak   *SensorIntegrationFeatureCapability `json:"waterLeak,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorFeatureFlags) UnmarshalJSON(data []byte) error {
	type plain SensorFeatureFlags
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorFeatureFlags) MarshalJSON() ([]byte, error) {
	type plain SensorFeatureFlags
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorIntegrationFeatureCapability is an API object.
type SensorIntegrationFeatureCapability struct {
	ChannelCount int64 `json:"channelCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorIntegrationFeatureCapability) UnmarshalJSON(data []byte) error {
	type plain SensorIntegrationFeatureCapability
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorIntegrationFeatureCapability) MarshalJSON() ([]byte, error) {
	type plain SensorIntegrationFeatureCapability
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorMotionEvent is an API object.
type SensorMotionEvent struct {
	Device   string   `json:"device"`
	End      *float64 `json:"end,omitzero"`
	ID       string   `json:"id"`
	ModelKey string   `json:"modelKey"`
	Start    float64  `json:"start"`
	Type     string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorMotionEvent) UnmarshalJSON(data []byte) error {
	type plain SensorMotionEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorMotionEvent) MarshalJSON() ([]byte, error) {
	type plain SensorMotionEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorMotion"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorMountType lists the known values. Newer values are kept as they are.
type SensorMountType string

const (
	SensorMountTypeDoor   SensorMountType = "door"
	SensorMountTypeWindow SensorMountType = "window"
	SensorMountTypeGarage SensorMountType = "garage"
	SensorMountTypeLeak   SensorMountType = "leak"
	SensorMountTypeNone   SensorMountType = "none"
)

// SensorOpenEvent is an API object.
type SensorOpenEvent struct {
	Device   string                  `json:"device"`
	End      *float64                `json:"end,omitzero"`
	ID       string                  `json:"id"`
	Metadata SensorOpenEventMetadata `json:"metadata"`
	ModelKey string                  `json:"modelKey"`
	Start    float64                 `json:"start"`
	Type     string                  `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorOpenEvent) UnmarshalJSON(data []byte) error {
	type plain SensorOpenEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorOpenEvent) MarshalJSON() ([]byte, error) {
	type plain SensorOpenEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorOpened"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorOpenEventMetadata is an API object.
type SensorOpenEventMetadata struct {
	SensorMountType SensorOpenEventMetadataSensorMountType `json:"sensorMountType"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorOpenEventMetadata) UnmarshalJSON(data []byte) error {
	type plain SensorOpenEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorOpenEventMetadata) MarshalJSON() ([]byte, error) {
	type plain SensorOpenEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorOpenEventMetadataSensorMountType is an API object.
type SensorOpenEventMetadataSensorMountType struct {
	Text SensorMountType `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorOpenEventMetadataSensorMountType) UnmarshalJSON(data []byte) error {
	type plain SensorOpenEventMetadataSensorMountType
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorOpenEventMetadataSensorMountType) MarshalJSON() ([]byte, error) {
	type plain SensorOpenEventMetadataSensorMountType
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorScheduleMode lists the known values. Newer values are kept as they are.
type SensorScheduleMode string

const (
	SensorScheduleModeAlways    SensorScheduleMode = "always"
	SensorScheduleModeWhenArmed SensorScheduleMode = "when_armed"
)

// SensorSmokeBatteryLowEvent is an API object.
type SensorSmokeBatteryLowEvent struct {
	Device   string   `json:"device"`
	End      *float64 `json:"end,omitzero"`
	ID       string   `json:"id"`
	ModelKey string   `json:"modelKey"`
	Start    float64  `json:"start"`
	Type     string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorSmokeBatteryLowEvent) UnmarshalJSON(data []byte) error {
	type plain SensorSmokeBatteryLowEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorSmokeBatteryLowEvent) MarshalJSON() ([]byte, error) {
	type plain SensorSmokeBatteryLowEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorSmokeBatteryLow"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorSmokeEndOfLifeEvent is an API object.
type SensorSmokeEndOfLifeEvent struct {
	Device   string   `json:"device"`
	End      *float64 `json:"end,omitzero"`
	ID       string   `json:"id"`
	ModelKey string   `json:"modelKey"`
	Start    float64  `json:"start"`
	Type     string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorSmokeEndOfLifeEvent) UnmarshalJSON(data []byte) error {
	type plain SensorSmokeEndOfLifeEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorSmokeEndOfLifeEvent) MarshalJSON() ([]byte, error) {
	type plain SensorSmokeEndOfLifeEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorSmokeEndOfLife"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorSmokeFaultEvent is an API object.
type SensorSmokeFaultEvent struct {
	Device   string   `json:"device"`
	End      *float64 `json:"end,omitzero"`
	ID       string   `json:"id"`
	ModelKey string   `json:"modelKey"`
	Start    float64  `json:"start"`
	Type     string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorSmokeFaultEvent) UnmarshalJSON(data []byte) error {
	type plain SensorSmokeFaultEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorSmokeFaultEvent) MarshalJSON() ([]byte, error) {
	type plain SensorSmokeFaultEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorSmokeFault"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorSmokeNeedsCleaningEvent is an API object.
type SensorSmokeNeedsCleaningEvent struct {
	Device   string   `json:"device"`
	End      *float64 `json:"end,omitzero"`
	ID       string   `json:"id"`
	ModelKey string   `json:"modelKey"`
	Start    float64  `json:"start"`
	Type     string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorSmokeNeedsCleaningEvent) UnmarshalJSON(data []byte) error {
	type plain SensorSmokeNeedsCleaningEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorSmokeNeedsCleaningEvent) MarshalJSON() ([]byte, error) {
	type plain SensorSmokeNeedsCleaningEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorSmokeNeedsCleaning"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorSmokeTestEvent is an API object.
type SensorSmokeTestEvent struct {
	Device   string                       `json:"device"`
	End      *float64                     `json:"end,omitzero"`
	ID       string                       `json:"id"`
	Metadata SensorSmokeTestEventMetadata `json:"metadata"`
	ModelKey string                       `json:"modelKey"`
	Start    float64                      `json:"start"`
	Type     string                       `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorSmokeTestEvent) UnmarshalJSON(data []byte) error {
	type plain SensorSmokeTestEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorSmokeTestEvent) MarshalJSON() ([]byte, error) {
	type plain SensorSmokeTestEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorSmokeTest"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorSmokeTestEventMetadata is an API object.
type SensorSmokeTestEventMetadata struct {
	Source *SensorSmokeTestEventMetadataSource `json:"source,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorSmokeTestEventMetadata) UnmarshalJSON(data []byte) error {
	type plain SensorSmokeTestEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorSmokeTestEventMetadata) MarshalJSON() ([]byte, error) {
	type plain SensorSmokeTestEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorSmokeTestEventMetadataSource lists the known values. Newer values are kept as they are.
type SensorSmokeTestEventMetadataSource string

const (
	SensorSmokeTestEventMetadataSourceRemote SensorSmokeTestEventMetadataSource = "remote"
	SensorSmokeTestEventMetadataSourceLocal  SensorSmokeTestEventMetadataSource = "local"
)

// SensorStats is an API object.
type SensorStats struct {
	Humidity    *SensorStatsHumidity    `json:"humidity,omitzero"`
	Light       *SensorStatsLight       `json:"light,omitzero"`
	Temperature *SensorStatsTemperature `json:"temperature,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorStats) UnmarshalJSON(data []byte) error {
	type plain SensorStats
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorStats) MarshalJSON() ([]byte, error) {
	type plain SensorStats
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorStatsHumidity is an API object.
type SensorStatsHumidity struct {
	Status *SensorStatus `json:"status,omitzero"`
	Value  *float64      `json:"value,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorStatsHumidity) UnmarshalJSON(data []byte) error {
	type plain SensorStatsHumidity
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorStatsHumidity) MarshalJSON() ([]byte, error) {
	type plain SensorStatsHumidity
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorStatsLight is an API object.
type SensorStatsLight struct {
	Status *SensorStatus `json:"status,omitzero"`
	Value  *float64      `json:"value,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorStatsLight) UnmarshalJSON(data []byte) error {
	type plain SensorStatsLight
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorStatsLight) MarshalJSON() ([]byte, error) {
	type plain SensorStatsLight
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorStatsTemperature is an API object.
type SensorStatsTemperature struct {
	Status *SensorStatus `json:"status,omitzero"`
	Value  *float64      `json:"value,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorStatsTemperature) UnmarshalJSON(data []byte) error {
	type plain SensorStatsTemperature
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorStatsTemperature) MarshalJSON() ([]byte, error) {
	type plain SensorStatsTemperature
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorStatus lists the known values. Newer values are kept as they are.
type SensorStatus string

const (
	SensorStatusNeutral SensorStatus = "neutral"
	SensorStatusLow     SensorStatus = "low"
	SensorStatusSafe    SensorStatus = "safe"
	SensorStatusHigh    SensorStatus = "high"
	SensorStatusUnknown SensorStatus = "unknown"
)

// SensorTamperEvent is an API object.
type SensorTamperEvent struct {
	Device   string   `json:"device"`
	End      *float64 `json:"end,omitzero"`
	ID       string   `json:"id"`
	ModelKey string   `json:"modelKey"`
	Start    float64  `json:"start"`
	Type     string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorTamperEvent) UnmarshalJSON(data []byte) error {
	type plain SensorTamperEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorTamperEvent) MarshalJSON() ([]byte, error) {
	type plain SensorTamperEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorTamper"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorVapeEvent is an API object.
type SensorVapeEvent struct {
	Device   string   `json:"device"`
	End      *float64 `json:"end,omitzero"`
	ID       string   `json:"id"`
	ModelKey string   `json:"modelKey"`
	Start    float64  `json:"start"`
	Type     string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorVapeEvent) UnmarshalJSON(data []byte) error {
	type plain SensorVapeEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorVapeEvent) MarshalJSON() ([]byte, error) {
	type plain SensorVapeEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorVape"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorWaterLeakEvent is an API object.
type SensorWaterLeakEvent struct {
	Device   string                       `json:"device"`
	End      *float64                     `json:"end,omitzero"`
	ID       string                       `json:"id"`
	Metadata SensorWaterLeakEventMetadata `json:"metadata"`
	ModelKey string                       `json:"modelKey"`
	Start    float64                      `json:"start"`
	Type     string                       `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorWaterLeakEvent) UnmarshalJSON(data []byte) error {
	type plain SensorWaterLeakEvent
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorWaterLeakEvent) MarshalJSON() ([]byte, error) {
	type plain SensorWaterLeakEvent
	if m.ModelKey == "" {
		m.ModelKey = "event"
	}
	if m.Type == "" {
		m.Type = "sensorWaterLeak"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorWaterLeakEventMetadata is an API object.
type SensorWaterLeakEventMetadata struct {
	SensorMountType SensorWaterLeakEventMetadataSensorMountType `json:"sensorMountType"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorWaterLeakEventMetadata) UnmarshalJSON(data []byte) error {
	type plain SensorWaterLeakEventMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorWaterLeakEventMetadata) MarshalJSON() ([]byte, error) {
	type plain SensorWaterLeakEventMetadata
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorWaterLeakEventMetadataSensorMountType is an API object.
type SensorWaterLeakEventMetadataSensorMountType struct {
	Text SensorMountType `json:"text"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorWaterLeakEventMetadataSensorMountType) UnmarshalJSON(data []byte) error {
	type plain SensorWaterLeakEventMetadataSensorMountType
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorWaterLeakEventMetadataSensorMountType) MarshalJSON() ([]byte, error) {
	type plain SensorWaterLeakEventMetadataSensorMountType
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorsPatchRequest is an API object.
type SensorsPatchRequest struct {
	AlarmSettings                 *AlarmSettings                   `json:"alarmSettings,omitzero"`
	ArmProfileIDs                 []string                         `json:"armProfileIds,omitzero"`
	GlassBreakSettings            *GlassBreakSettings              `json:"glassBreakSettings,omitzero"`
	HasCustomSensitivityWhenArmed *bool                            `json:"hasCustomSensitivityWhenArmed,omitzero"`
	HumiditySettings              *HumiditySettings                `json:"humiditySettings,omitzero"`
	LightSettings                 *LightSettings                   `json:"lightSettings,omitzero"`
	MotionSettings                *MotionSettings                  `json:"motionSettings,omitzero"`
	Name                          *string                          `json:"name,omitzero"`
	ScheduleMode                  *SensorsPatchRequestScheduleMode `json:"scheduleMode,omitzero"`
	TemperatureSettings           *TemperatureSettings             `json:"temperatureSettings,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SensorsPatchRequest) UnmarshalJSON(data []byte) error {
	type plain SensorsPatchRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SensorsPatchRequest) MarshalJSON() ([]byte, error) {
	type plain SensorsPatchRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// SensorsPatchRequestScheduleMode lists the known values. Newer values are kept as they are.
type SensorsPatchRequestScheduleMode string

const (
	SensorsPatchRequestScheduleModeAlways    SensorsPatchRequestScheduleMode = "always"
	SensorsPatchRequestScheduleModeWhenArmed SensorsPatchRequestScheduleMode = "when_armed"
)

// SignalState is an API object.
type SignalState struct {
	SignalQuality  *float64 `json:"signalQuality,omitzero"`
	SignalStrength *float64 `json:"signalStrength,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SignalState) UnmarshalJSON(data []byte) error {
	type plain SignalState
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SignalState) MarshalJSON() ([]byte, error) {
	type plain SignalState
	return core.EncodeObject(plain(m), m.Extra)
}

// Siren is an API object.
type Siren struct {
	ConnectionType          SirenConnectionType      `json:"connectionType"`
	Guid                    *string                  `json:"guid,omitzero"`
	ID                      string                   `json:"id"`
	LedSettings             SirenLedSettingsExternal `json:"ledSettings"`
	Mac                     string                   `json:"mac"`
	ModelKey                string                   `json:"modelKey"`
	Name                    *string                  `json:"name,omitzero"`
	SirenStatus             SirenStatus              `json:"sirenStatus"`
	State                   DeviceState              `json:"state"`
	Type                    *string                  `json:"type,omitzero"`
	Volume                  int64                    `json:"volume"`
	WirelessConnectionState WirelessConnectionState  `json:"wirelessConnectionState"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Siren) UnmarshalJSON(data []byte) error {
	type plain Siren
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Siren) MarshalJSON() ([]byte, error) {
	type plain Siren
	if m.ModelKey == "" {
		m.ModelKey = "siren"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SirenConnectionType lists the known values. Newer values are kept as they are.
type SirenConnectionType string

const (
	SirenConnectionTypeUcp4 SirenConnectionType = "ucp4"
	SirenConnectionTypeLora SirenConnectionType = "lora"
)

// SirenLedSettingsExternal is an API object.
type SirenLedSettingsExternal struct {
	IsEnabled bool `json:"isEnabled"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SirenLedSettingsExternal) UnmarshalJSON(data []byte) error {
	type plain SirenLedSettingsExternal
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SirenLedSettingsExternal) MarshalJSON() ([]byte, error) {
	type plain SirenLedSettingsExternal
	return core.EncodeObject(plain(m), m.Extra)
}

// SirenStatus is an API object.
type SirenStatus struct {
	ActivatedAt *float64 `json:"activatedAt,omitzero"`
	Duration    *float64 `json:"duration,omitzero"`
	IsActive    bool     `json:"isActive"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SirenStatus) UnmarshalJSON(data []byte) error {
	type plain SirenStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SirenStatus) MarshalJSON() ([]byte, error) {
	type plain SirenStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// SirensPatchRequest is an API object.
type SirensPatchRequest struct {
	LedSettings *SirenLedSettingsExternal `json:"ledSettings,omitzero"`
	Name        *string                   `json:"name,omitzero"`
	Volume      *int64                    `json:"volume,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SirensPatchRequest) UnmarshalJSON(data []byte) error {
	type plain SirensPatchRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SirensPatchRequest) MarshalJSON() ([]byte, error) {
	type plain SirensPatchRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// SirensPlayRequest is an API object.
type SirensPlayRequest struct {
	Duration *float64 `json:"duration,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SirensPlayRequest) UnmarshalJSON(data []byte) error {
	type plain SirensPlayRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SirensPlayRequest) MarshalJSON() ([]byte, error) {
	type plain SirensPlayRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// SirensTestSoundRequest is an API object.
type SirensTestSoundRequest struct {
	Volume *int64 `json:"volume,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SirensTestSoundRequest) UnmarshalJSON(data []byte) error {
	type plain SirensTestSoundRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SirensTestSoundRequest) MarshalJSON() ([]byte, error) {
	type plain SirensTestSoundRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// SmartDetectSettings is an API object.
type SmartDetectSettings struct {
	AudioTypes  []AudioType  `json:"audioTypes"`
	ObjectTypes []ObjectType `json:"objectTypes"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SmartDetectSettings) UnmarshalJSON(data []byte) error {
	type plain SmartDetectSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SmartDetectSettings) MarshalJSON() ([]byte, error) {
	type plain SmartDetectSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// SnapshotChannel lists the known values. Newer values are kept as they are.
type SnapshotChannel string

const (
	SnapshotChannelMain    SnapshotChannel = "main"
	SnapshotChannelPackage SnapshotChannel = "package"
)

// Speaker is an API object.
type Speaker struct {
	FeatureFlags SpeakerFeatureFlags `json:"featureFlags"`
	Guid         *string             `json:"guid,omitzero"`
	ID           string              `json:"id"`
	IsMicEnabled bool                `json:"isMicEnabled"`
	Mac          string              `json:"mac"`
	MicVolume    int64               `json:"micVolume"`
	ModelKey     string              `json:"modelKey"`
	Name         *string             `json:"name,omitzero"`
	SpeakerState SpeakerState        `json:"speakerState"`
	State        DeviceState         `json:"state"`
	Type         *string             `json:"type,omitzero"`
	Volume       int64               `json:"volume"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Speaker) UnmarshalJSON(data []byte) error {
	type plain Speaker
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Speaker) MarshalJSON() ([]byte, error) {
	type plain Speaker
	if m.ModelKey == "" {
		m.ModelKey = "speaker"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SpeakerFeatureFlags is an API object.
type SpeakerFeatureFlags struct {
	HasMic bool `json:"hasMic"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SpeakerFeatureFlags) UnmarshalJSON(data []byte) error {
	type plain SpeakerFeatureFlags
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SpeakerFeatureFlags) MarshalJSON() ([]byte, error) {
	type plain SpeakerFeatureFlags
	return core.EncodeObject(plain(m), m.Extra)
}

// SpeakerState is an API object.
type SpeakerState struct {
	Mode   SpeakerStateMode   `json:"mode"`
	Status SpeakerStateStatus `json:"status"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SpeakerState) UnmarshalJSON(data []byte) error {
	type plain SpeakerState
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SpeakerState) MarshalJSON() ([]byte, error) {
	type plain SpeakerState
	return core.EncodeObject(plain(m), m.Extra)
}

// SpeakerStateMode lists the known values. Newer values are kept as they are.
type SpeakerStateMode string

const (
	SpeakerStateModeListen SpeakerStateMode = "listen"
	SpeakerStateModeTalk   SpeakerStateMode = "talk"
)

// SpeakerStateStatus lists the known values. Newer values are kept as they are.
type SpeakerStateStatus string

const (
	SpeakerStateStatusIdle       SpeakerStateStatus = "idle"
	SpeakerStateStatusStreaming  SpeakerStateStatus = "streaming"
	SpeakerStateStatusPlaying    SpeakerStateStatus = "playing"
	SpeakerStateStatusTtsPlaying SpeakerStateStatus = "tts_playing"
	SpeakerStateStatusUploading  SpeakerStateStatus = "uploading"
)

// SpeakersPatchRequest is an API object.
type SpeakersPatchRequest struct {
	IsMicEnabled *bool   `json:"isMicEnabled,omitzero"`
	MicVolume    *int64  `json:"micVolume,omitzero"`
	Name         *string `json:"name,omitzero"`
	Volume       *int64  `json:"volume,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SpeakersPatchRequest) UnmarshalJSON(data []byte) error {
	type plain SpeakersPatchRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SpeakersPatchRequest) MarshalJSON() ([]byte, error) {
	type plain SpeakersPatchRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// SpeakersTestSoundRequest is an API object.
type SpeakersTestSoundRequest struct {
	Volume *int64 `json:"volume,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SpeakersTestSoundRequest) UnmarshalJSON(data []byte) error {
	type plain SpeakersTestSoundRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SpeakersTestSoundRequest) MarshalJSON() ([]byte, error) {
	type plain SpeakersTestSoundRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// TalkbackSession is an API object.
type TalkbackSession struct {
	BitsPerSample int64  `json:"bitsPerSample"`
	Codec         string `json:"codec"`
	SamplingRate  int64  `json:"samplingRate"`
	URL           string `json:"url"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *TalkbackSession) UnmarshalJSON(data []byte) error {
	type plain TalkbackSession
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m TalkbackSession) MarshalJSON() ([]byte, error) {
	type plain TalkbackSession
	return core.EncodeObject(plain(m), m.Extra)
}

// TemperatureSettings is an API object.
type TemperatureSettings struct {
	HighThreshold *float64 `json:"highThreshold,omitzero"`
	IsEnabled     *bool    `json:"isEnabled,omitzero"`
	LowThreshold  *float64 `json:"lowThreshold,omitzero"`
	Margin        *float64 `json:"margin,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *TemperatureSettings) UnmarshalJSON(data []byte) error {
	type plain TemperatureSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m TemperatureSettings) MarshalJSON() ([]byte, error) {
	type plain TemperatureSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// UlpUser is an API object.
type UlpUser struct {
	Email     string        `json:"email"`
	FirstName string        `json:"firstName"`
	FullName  string        `json:"fullName"`
	ID        string        `json:"id"`
	LastName  string        `json:"lastName"`
	ModelKey  string        `json:"modelKey"`
	Status    UlpUserStatus `json:"status"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *UlpUser) UnmarshalJSON(data []byte) error {
	type plain UlpUser
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m UlpUser) MarshalJSON() ([]byte, error) {
	type plain UlpUser
	if m.ModelKey == "" {
		m.ModelKey = "ulpUser"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// UlpUserStatus lists the known values. Newer values are kept as they are.
type UlpUserStatus string

const (
	UlpUserStatusActive      UlpUserStatus = "ACTIVE"
	UlpUserStatusDeactivated UlpUserStatus = "DEACTIVATED"
)

// User is an API object.
type User struct {
	Email       *string `json:"email,omitzero"`
	FirstName   *string `json:"firstName,omitzero"`
	ID          string  `json:"id"`
	LastName    *string `json:"lastName,omitzero"`
	ModelKey    string  `json:"modelKey"`
	Name        string  `json:"name"`
	UcoreUserID *string `json:"ucoreUserId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *User) UnmarshalJSON(data []byte) error {
	type plain User
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m User) MarshalJSON() ([]byte, error) {
	type plain User
	if m.ModelKey == "" {
		m.ModelKey = "user"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// VideoMode lists the known values. Newer values are kept as they are.
type VideoMode string

const (
	VideoModeDefault       VideoMode = "default"
	VideoModeHighFps       VideoMode = "highFps"
	VideoModeSport         VideoMode = "sport"
	VideoModeSlowShutter   VideoMode = "slowShutter"
	VideoModeLprReflex     VideoMode = "lprReflex"
	VideoModeLprNoneReflex VideoMode = "lprNoneReflex"
	VideoModeAntiFlicker   VideoMode = "antiFlicker"
)

// Viewer is an API object.
type Viewer struct {
	Guid        *string     `json:"guid,omitzero"`
	ID          string      `json:"id"`
	Liveview    *string     `json:"liveview,omitzero"`
	Mac         string      `json:"mac"`
	ModelKey    string      `json:"modelKey"`
	Name        *string     `json:"name,omitzero"`
	State       DeviceState `json:"state"`
	StreamLimit float64     `json:"streamLimit"`
	Type        *string     `json:"type,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Viewer) UnmarshalJSON(data []byte) error {
	type plain Viewer
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Viewer) MarshalJSON() ([]byte, error) {
	type plain Viewer
	if m.ModelKey == "" {
		m.ModelKey = "viewer"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ViewersPatchRequest is an API object.
type ViewersPatchRequest struct {
	Liveview *string `json:"liveview,omitzero"`
	Name     *string `json:"name,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ViewersPatchRequest) UnmarshalJSON(data []byte) error {
	type plain ViewersPatchRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ViewersPatchRequest) MarshalJSON() ([]byte, error) {
	type plain ViewersPatchRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// WirelessBatteryStatus is an API object.
type WirelessBatteryStatus struct {
	IsLow      bool     `json:"isLow"`
	Percentage *float64 `json:"percentage,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WirelessBatteryStatus) UnmarshalJSON(data []byte) error {
	type plain WirelessBatteryStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WirelessBatteryStatus) MarshalJSON() ([]byte, error) {
	type plain WirelessBatteryStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// WirelessConnectionState is an API object.
type WirelessConnectionState struct {
	BatteryStatus WirelessBatteryStatus `json:"batteryStatus"`
	Bridge        *string               `json:"bridge,omitzero"`
	SignalState   SignalState           `json:"signalState"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WirelessConnectionState) UnmarshalJSON(data []byte) error {
	type plain WirelessConnectionState
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WirelessConnectionState) MarshalJSON() ([]byte, error) {
	type plain WirelessConnectionState
	return core.EncodeObject(plain(m), m.Extra)
}
