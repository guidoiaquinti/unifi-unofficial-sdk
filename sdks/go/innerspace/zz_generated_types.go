// Code generated from the official UniFi InnerSpace API v1.3.23. DO NOT EDIT.

package innerspace

import (
	"encoding/json"
	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"
)

// APIVersion is the contract version this package was generated from.
const APIVersion = "v1.3.23"

// AccessPoint is an API object.
type AccessPoint struct {
	Azimuth     float64           `json:"azimuth"`
	FloorPlanID string            `json:"floor_plan_id"`
	Height      float64           `json:"height"`
	ID          string            `json:"id"`
	Mac         *string           `json:"mac,omitzero"`
	Model       string            `json:"model"`
	Mount       *AccessPointMount `json:"mount,omitzero"`
	Name        string            `json:"name"`
	Serial      *string           `json:"serial,omitzero"`
	Status      AccessPointStatus `json:"status"`
	X           float64           `json:"x"`
	Y           float64           `json:"y"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AccessPoint) UnmarshalJSON(data []byte) error {
	type plain AccessPoint
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AccessPoint) MarshalJSON() ([]byte, error) {
	type plain AccessPoint
	return core.EncodeObject(plain(m), m.Extra)
}

// AccessPointList is an API object.
type AccessPointList struct {
	AccessPoints []AccessPoint `json:"access_points"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AccessPointList) UnmarshalJSON(data []byte) error {
	type plain AccessPointList
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AccessPointList) MarshalJSON() ([]byte, error) {
	type plain AccessPointList
	return core.EncodeObject(plain(m), m.Extra)
}

// AccessPointMount lists the known values. Newer values are kept as they are.
type AccessPointMount string

const (
	AccessPointMountCeiling AccessPointMount = "ceiling"
	AccessPointMountWall    AccessPointMount = "wall"
	AccessPointMountRack    AccessPointMount = "rack"
	AccessPointMountFloor   AccessPointMount = "floor"
)

// AccessPointStatus lists the known values. Newer values are kept as they are.
type AccessPointStatus string

const (
	AccessPointStatusOnline  AccessPointStatus = "online"
	AccessPointStatusOffline AccessPointStatus = "offline"
)

// AttenuationObjectType is an API object.
type AttenuationObjectType struct {
	ID        string `json:"id"`
	Name      string `json:"name"`
	ProjectID string `json:"projectId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AttenuationObjectType) UnmarshalJSON(data []byte) error {
	type plain AttenuationObjectType
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AttenuationObjectType) MarshalJSON() ([]byte, error) {
	type plain AttenuationObjectType
	return core.EncodeObject(plain(m), m.Extra)
}

// FloorPlan is an API object.
type FloorPlan struct {
	FloorNumber *float64 `json:"floor_number,omitzero"`
	Height      *float64 `json:"height,omitzero"`
	ID          string   `json:"id"`
	ImageURL    *string  `json:"image_url,omitzero"`
	Name        string   `json:"name"`
	OriginX     *float64 `json:"origin_x,omitzero"`
	OriginY     *float64 `json:"origin_y,omitzero"`
	Ppm         *float64 `json:"ppm,omitzero"`
	SiteID      *string  `json:"site_id,omitzero"`
	Width       *float64 `json:"width,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FloorPlan) UnmarshalJSON(data []byte) error {
	type plain FloorPlan
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FloorPlan) MarshalJSON() ([]byte, error) {
	type plain FloorPlan
	return core.EncodeObject(plain(m), m.Extra)
}

// FloorPlanList is an API object.
type FloorPlanList struct {
	FloorPlans []FloorPlan `json:"floor_plans"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FloorPlanList) UnmarshalJSON(data []byte) error {
	type plain FloorPlanList
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FloorPlanList) MarshalJSON() ([]byte, error) {
	type plain FloorPlanList
	return core.EncodeObject(plain(m), m.Extra)
}

// GetProjectMode lists the known values. Newer values are kept as they are.
type GetProjectMode string

const (
	GetProjectModeN3D GetProjectMode = "3D"
	GetProjectModeN2D GetProjectMode = "2D"
)

// Inventory is an API object.
type Inventory struct {
	Devices []InventoryDevice `json:"devices"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Inventory) UnmarshalJSON(data []byte) error {
	type plain Inventory
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Inventory) MarshalJSON() ([]byte, error) {
	type plain Inventory
	return core.EncodeObject(plain(m), m.Extra)
}

// InventoryDevice is an API object.
type InventoryDevice struct {
	ID     string  `json:"id"`
	Mac    *string `json:"mac,omitzero"`
	Model  string  `json:"model"`
	Name   string  `json:"name"`
	Serial *string `json:"serial,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *InventoryDevice) UnmarshalJSON(data []byte) error {
	type plain InventoryDevice
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m InventoryDevice) MarshalJSON() ([]byte, error) {
	type plain InventoryDevice
	return core.EncodeObject(plain(m), m.Extra)
}

// Plan is an API object.
type Plan struct {
	Attenuation *float64      `json:"attenuation,omitzero"`
	CreatedAt   string        `json:"createdAt"`
	ID          string        `json:"id"`
	Location    *PlanLocation `json:"location,omitzero"`
	Ordering    float64       `json:"ordering"`
	ProjectID   string        `json:"projectId"`
	SiteID      *string       `json:"siteId,omitzero"`
	Title       string        `json:"title"`
	Type        PlanType      `json:"type"`
	UpdatedAt   string        `json:"updatedAt"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Plan) UnmarshalJSON(data []byte) error {
	type plain Plan
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Plan) MarshalJSON() ([]byte, error) {
	type plain Plan
	return core.EncodeObject(plain(m), m.Extra)
}

// PlanLocation is an API object.
type PlanLocation struct {
	Latitude  float64 `json:"latitude"`
	Longitude float64 `json:"longitude"`
	Zoom      float64 `json:"zoom"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *PlanLocation) UnmarshalJSON(data []byte) error {
	type plain PlanLocation
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m PlanLocation) MarshalJSON() ([]byte, error) {
	type plain PlanLocation
	return core.EncodeObject(plain(m), m.Extra)
}

// PlanType lists the known values. Newer values are kept as they are.
type PlanType string

const (
	PlanTypeReal   PlanType = "real"
	PlanTypeBlank  PlanType = "blank"
	PlanTypeSample PlanType = "sample"
	PlanTypeGeo    PlanType = "geo"
)

// Product is an API object.
type Product struct {
	ID  string  `json:"id"`
	Sku *string `json:"sku,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Product) UnmarshalJSON(data []byte) error {
	type plain Product
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Product) MarshalJSON() ([]byte, error) {
	type plain Product
	return core.EncodeObject(plain(m), m.Extra)
}

// Project is an API object.
type Project struct {
	CreatedAt string `json:"createdAt"`
	ID        string `json:"id"`
	Title     string `json:"title"`
	UpdatedAt string `json:"updatedAt"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Project) UnmarshalJSON(data []byte) error {
	type plain Project
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Project) MarshalJSON() ([]byte, error) {
	type plain Project
	return core.EncodeObject(plain(m), m.Extra)
}

// ProjectData is an API object.
type ProjectData struct {
	AttenuationObjectTypes []AttenuationObjectType `json:"attenuationObjectTypes"`
	Plans                  []Plan                  `json:"plans"`
	Products               []Product               `json:"products"`
	Project                Project                 `json:"project"`
	Shapes                 []Shape                 `json:"shapes"`
	WallTypes              []WallType              `json:"wallTypes"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ProjectData) UnmarshalJSON(data []byte) error {
	type plain ProjectData
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ProjectData) MarshalJSON() ([]byte, error) {
	type plain ProjectData
	return core.EncodeObject(plain(m), m.Extra)
}

// ProjectResponse is an API object.
type ProjectResponse struct {
	Data ProjectData `json:"data"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ProjectResponse) UnmarshalJSON(data []byte) error {
	type plain ProjectResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ProjectResponse) MarshalJSON() ([]byte, error) {
	type plain ProjectResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// Shape holds one of its variants. Only Raw is set when the type is newer than this SDK.
type Shape struct {
	ShapeAttenuationObject *ShapeAttenuationObject
	ShapeCalibration       *ShapeCalibration
	ShapeDevice            *ShapeDevice
	ShapeMap               *ShapeMap
	ShapeScale             *ShapeScale
	ShapeWall              *ShapeWall
	Raw                    json.RawMessage
}

func (m *Shape) UnmarshalJSON(data []byte) error {
	*m = Shape{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "attenuationObject":
		return json.Unmarshal(data, &m.ShapeAttenuationObject)
	case "calibration":
		return json.Unmarshal(data, &m.ShapeCalibration)
	case "device":
		return json.Unmarshal(data, &m.ShapeDevice)
	case "map":
		return json.Unmarshal(data, &m.ShapeMap)
	case "scale":
		return json.Unmarshal(data, &m.ShapeScale)
	case "wall":
		return json.Unmarshal(data, &m.ShapeWall)
	}
	return nil
}

func (m Shape) MarshalJSON() ([]byte, error) {
	switch {
	case m.ShapeAttenuationObject != nil:
		return json.Marshal(m.ShapeAttenuationObject)
	case m.ShapeCalibration != nil:
		return json.Marshal(m.ShapeCalibration)
	case m.ShapeDevice != nil:
		return json.Marshal(m.ShapeDevice)
	case m.ShapeMap != nil:
		return json.Marshal(m.ShapeMap)
	case m.ShapeScale != nil:
		return json.Marshal(m.ShapeScale)
	case m.ShapeWall != nil:
		return json.Marshal(m.ShapeWall)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// ShapeAttenuationObject is an API object.
type ShapeAttenuationObject struct {
	AttenuationObjectTypeID *string                          `json:"attenuationObjectTypeId,omitzero"`
	CreatedAt               *string                          `json:"createdAt,omitzero"`
	ID                      string                           `json:"id"`
	PlanID                  *string                          `json:"planId,omitzero"`
	Position                []ShapeAttenuationObjectPosition `json:"position"`
	ProjectID               string                           `json:"projectId"`
	Status                  float64                          `json:"status"`
	Type                    string                           `json:"type"`
	UpdatedAt               *string                          `json:"updatedAt,omitzero"`
	Variant                 ShapeAttenuationObjectVariant    `json:"variant"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeAttenuationObject) UnmarshalJSON(data []byte) error {
	type plain ShapeAttenuationObject
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeAttenuationObject) MarshalJSON() ([]byte, error) {
	type plain ShapeAttenuationObject
	if m.Type == "" {
		m.Type = "attenuationObject"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeAttenuationObjectPosition is an API object.
type ShapeAttenuationObjectPosition struct {
	X float64 `json:"x"`
	Y float64 `json:"y"`
	Z float64 `json:"z"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeAttenuationObjectPosition) UnmarshalJSON(data []byte) error {
	type plain ShapeAttenuationObjectPosition
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeAttenuationObjectPosition) MarshalJSON() ([]byte, error) {
	type plain ShapeAttenuationObjectPosition
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeAttenuationObjectVariant lists the known values. Newer values are kept as they are.
type ShapeAttenuationObjectVariant string

const (
	ShapeAttenuationObjectVariantCustom         ShapeAttenuationObjectVariant = "custom"
	ShapeAttenuationObjectVariantCar            ShapeAttenuationObjectVariant = "car"
	ShapeAttenuationObjectVariantCubicles       ShapeAttenuationObjectVariant = "cubicles"
	ShapeAttenuationObjectVariantElevator       ShapeAttenuationObjectVariant = "elevator"
	ShapeAttenuationObjectVariantFoliageHeavy   ShapeAttenuationObjectVariant = "foliage_heavy"
	ShapeAttenuationObjectVariantFoliageLight   ShapeAttenuationObjectVariant = "foliage_light"
	ShapeAttenuationObjectVariantHumanCrowd     ShapeAttenuationObjectVariant = "human_crowd"
	ShapeAttenuationObjectVariantMachinery      ShapeAttenuationObjectVariant = "machinery"
	ShapeAttenuationObjectVariantServerRack     ShapeAttenuationObjectVariant = "server_rack"
	ShapeAttenuationObjectVariantShelfSmall     ShapeAttenuationObjectVariant = "shelf_small"
	ShapeAttenuationObjectVariantShelfMedium    ShapeAttenuationObjectVariant = "shelf_medium"
	ShapeAttenuationObjectVariantShelfWarehouse ShapeAttenuationObjectVariant = "shelf_warehouse"
	ShapeAttenuationObjectVariantTruck          ShapeAttenuationObjectVariant = "truck"
)

// ShapeCalibration is an API object.
type ShapeCalibration struct {
	CreatedAt     *string                         `json:"createdAt,omitzero"`
	DeviceID      string                          `json:"deviceId"`
	ID            string                          `json:"id"`
	PlanID        *string                         `json:"planId,omitzero"`
	Position      []ShapeCalibrationPosition      `json:"position"`
	ProjectID     string                          `json:"projectId"`
	Status        float64                         `json:"status"`
	Type          string                          `json:"type"`
	UpdatedAt     *string                         `json:"updatedAt,omitzero"`
	VideoPosition []ShapeCalibrationVideoPosition `json:"videoPosition"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeCalibration) UnmarshalJSON(data []byte) error {
	type plain ShapeCalibration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeCalibration) MarshalJSON() ([]byte, error) {
	type plain ShapeCalibration
	if m.Type == "" {
		m.Type = "calibration"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeCalibrationPosition is an API object.
type ShapeCalibrationPosition struct {
	X float64 `json:"x"`
	Y float64 `json:"y"`
	Z float64 `json:"z"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeCalibrationPosition) UnmarshalJSON(data []byte) error {
	type plain ShapeCalibrationPosition
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeCalibrationPosition) MarshalJSON() ([]byte, error) {
	type plain ShapeCalibrationPosition
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeCalibrationVideoPosition is an API object.
type ShapeCalibrationVideoPosition struct {
	X float64 `json:"x"`
	Y float64 `json:"y"`
	Z float64 `json:"z"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeCalibrationVideoPosition) UnmarshalJSON(data []byte) error {
	type plain ShapeCalibrationVideoPosition
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeCalibrationVideoPosition) MarshalJSON() ([]byte, error) {
	type plain ShapeCalibrationVideoPosition
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeDevice is an API object.
type ShapeDevice struct {
	Antenna    *ShapeDeviceAntenna   `json:"antenna,omitzero"`
	ChildIndex *float64              `json:"childIndex,omitzero"`
	CreatedAt  *string               `json:"createdAt,omitzero"`
	ID         string                `json:"id"`
	Location   []float64             `json:"location,omitzero"`
	Meta       *ShapeDeviceMeta      `json:"meta,omitzero"`
	Mount      *ShapeDeviceMount     `json:"mount,omitzero"`
	ParentID   *string               `json:"parentId,omitzero"`
	PlanID     *string               `json:"planId,omitzero"`
	Position   []ShapeDevicePosition `json:"position"`
	ProductID  string                `json:"productId"`
	ProjectID  string                `json:"projectId"`
	RackID     *string               `json:"rackId,omitzero"`
	RackOrder  []float64             `json:"rackOrder,omitzero"`
	Rotation   ShapeDeviceRotation   `json:"rotation"`
	Status     float64               `json:"status"`
	Title      string                `json:"title"`
	Type       string                `json:"type"`
	UpdatedAt  *string               `json:"updatedAt,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeDevice) UnmarshalJSON(data []byte) error {
	type plain ShapeDevice
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeDevice) MarshalJSON() ([]byte, error) {
	type plain ShapeDevice
	if m.Type == "" {
		m.Type = "device"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeDeviceAntenna lists the known values. Newer values are kept as they are.
type ShapeDeviceAntenna string

const (
	ShapeDeviceAntennaBuiltIn  ShapeDeviceAntenna = "builtIn"
	ShapeDeviceAntennaOmni     ShapeDeviceAntenna = "omni"
	ShapeDeviceAntennaPanel    ShapeDeviceAntenna = "panel"
	ShapeDeviceAntennaWide     ShapeDeviceAntenna = "wide"
	ShapeDeviceAntennaNarrow   ShapeDeviceAntenna = "narrow"
	ShapeDeviceAntennaDual     ShapeDeviceAntenna = "dual"
	ShapeDeviceAntennaStub     ShapeDeviceAntenna = "stub"
	ShapeDeviceAntennaTerminal ShapeDeviceAntenna = "terminal"
	ShapeDeviceAntennaHighGain ShapeDeviceAntenna = "highGain"
)

// ShapeDeviceMeta is an API object.
type ShapeDeviceMeta struct {
	IP  *string `json:"ip,omitzero"`
	Mac *string `json:"mac,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeDeviceMeta) UnmarshalJSON(data []byte) error {
	type plain ShapeDeviceMeta
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeDeviceMeta) MarshalJSON() ([]byte, error) {
	type plain ShapeDeviceMeta
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeDeviceMount lists the known values. Newer values are kept as they are.
type ShapeDeviceMount string

const (
	ShapeDeviceMountCeiling ShapeDeviceMount = "ceiling"
	ShapeDeviceMountWall    ShapeDeviceMount = "wall"
	ShapeDeviceMountRack    ShapeDeviceMount = "rack"
	ShapeDeviceMountFloor   ShapeDeviceMount = "floor"
)

// ShapeDevicePosition is an API object.
type ShapeDevicePosition struct {
	X float64 `json:"x"`
	Y float64 `json:"y"`
	Z float64 `json:"z"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeDevicePosition) UnmarshalJSON(data []byte) error {
	type plain ShapeDevicePosition
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeDevicePosition) MarshalJSON() ([]byte, error) {
	type plain ShapeDevicePosition
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeDeviceRotation is an API object.
type ShapeDeviceRotation struct {
	Base ShapeDeviceRotationBase `json:"base"`
	Pov  ShapeDeviceRotationPov  `json:"pov"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeDeviceRotation) UnmarshalJSON(data []byte) error {
	type plain ShapeDeviceRotation
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeDeviceRotation) MarshalJSON() ([]byte, error) {
	type plain ShapeDeviceRotation
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeDeviceRotationBase is an API object.
type ShapeDeviceRotationBase struct {
	W float64 `json:"w"`
	X float64 `json:"x"`
	Y float64 `json:"y"`
	Z float64 `json:"z"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeDeviceRotationBase) UnmarshalJSON(data []byte) error {
	type plain ShapeDeviceRotationBase
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeDeviceRotationBase) MarshalJSON() ([]byte, error) {
	type plain ShapeDeviceRotationBase
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeDeviceRotationPov is an API object.
type ShapeDeviceRotationPov struct {
	W float64 `json:"w"`
	X float64 `json:"x"`
	Y float64 `json:"y"`
	Z float64 `json:"z"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeDeviceRotationPov) UnmarshalJSON(data []byte) error {
	type plain ShapeDeviceRotationPov
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeDeviceRotationPov) MarshalJSON() ([]byte, error) {
	type plain ShapeDeviceRotationPov
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeMap is an API object.
type ShapeMap struct {
	AdditionalBinURL *string            `json:"additionalBinUrl,omitzero"`
	AdditionalZipURL *string            `json:"additionalZipUrl,omitzero"`
	CreatedAt        *string            `json:"createdAt,omitzero"`
	ID               string             `json:"id"`
	Opacity          float64            `json:"opacity"`
	PlanID           *string            `json:"planId,omitzero"`
	Position         []ShapeMapPosition `json:"position"`
	ProjectID        string             `json:"projectId"`
	Rotation         float64            `json:"rotation"`
	Scale            ShapeMapScale      `json:"scale"`
	Status           float64            `json:"status"`
	Type             string             `json:"type"`
	UpdatedAt        *string            `json:"updatedAt,omitzero"`
	URLImage         string             `json:"urlImage"`
	URLModel         *string            `json:"urlModel,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeMap) UnmarshalJSON(data []byte) error {
	type plain ShapeMap
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeMap) MarshalJSON() ([]byte, error) {
	type plain ShapeMap
	if m.Type == "" {
		m.Type = "map"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeMapPosition is an API object.
type ShapeMapPosition struct {
	X float64 `json:"x"`
	Y float64 `json:"y"`
	Z float64 `json:"z"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeMapPosition) UnmarshalJSON(data []byte) error {
	type plain ShapeMapPosition
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeMapPosition) MarshalJSON() ([]byte, error) {
	type plain ShapeMapPosition
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeMapScale is an API object.
type ShapeMapScale struct {
	X float64 `json:"x"`
	Y float64 `json:"y"`
	Z float64 `json:"z"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeMapScale) UnmarshalJSON(data []byte) error {
	type plain ShapeMapScale
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeMapScale) MarshalJSON() ([]byte, error) {
	type plain ShapeMapScale
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeScale is an API object.
type ShapeScale struct {
	ComputedScale *float64             `json:"computedScale,omitzero"`
	CreatedAt     *string              `json:"createdAt,omitzero"`
	DefaultHeight bool                 `json:"defaultHeight"`
	DefaultScale  bool                 `json:"defaultScale"`
	Height        *float64             `json:"height,omitzero"`
	ID            string               `json:"id"`
	PlanID        *string              `json:"planId,omitzero"`
	Position      []ShapeScalePosition `json:"position"`
	ProjectID     string               `json:"projectId"`
	Scale         *float64             `json:"scale,omitzero"`
	Status        float64              `json:"status"`
	Type          string               `json:"type"`
	UpdatedAt     *string              `json:"updatedAt,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeScale) UnmarshalJSON(data []byte) error {
	type plain ShapeScale
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeScale) MarshalJSON() ([]byte, error) {
	type plain ShapeScale
	if m.Type == "" {
		m.Type = "scale"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeScalePosition is an API object.
type ShapeScalePosition struct {
	X float64 `json:"x"`
	Y float64 `json:"y"`
	Z float64 `json:"z"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeScalePosition) UnmarshalJSON(data []byte) error {
	type plain ShapeScalePosition
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeScalePosition) MarshalJSON() ([]byte, error) {
	type plain ShapeScalePosition
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeWall is an API object.
type ShapeWall struct {
	CreatedAt        *string                     `json:"createdAt,omitzero"`
	ID               string                      `json:"id"`
	OriginalPosition []ShapeWallOriginalPosition `json:"originalPosition,omitzero"`
	PlanID           *string                     `json:"planId,omitzero"`
	Position         []ShapeWallPosition         `json:"position"`
	ProjectID        string                      `json:"projectId"`
	Status           float64                     `json:"status"`
	Type             string                      `json:"type"`
	UpdatedAt        *string                     `json:"updatedAt,omitzero"`
	Variant          ShapeWallVariant            `json:"variant"`
	WallTypeID       *string                     `json:"wallTypeId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeWall) UnmarshalJSON(data []byte) error {
	type plain ShapeWall
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeWall) MarshalJSON() ([]byte, error) {
	type plain ShapeWall
	if m.Type == "" {
		m.Type = "wall"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeWallOriginalPosition is an API object.
type ShapeWallOriginalPosition struct {
	X float64 `json:"x"`
	Y float64 `json:"y"`
	Z float64 `json:"z"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeWallOriginalPosition) UnmarshalJSON(data []byte) error {
	type plain ShapeWallOriginalPosition
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeWallOriginalPosition) MarshalJSON() ([]byte, error) {
	type plain ShapeWallOriginalPosition
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeWallPosition is an API object.
type ShapeWallPosition struct {
	X float64 `json:"x"`
	Y float64 `json:"y"`
	Z float64 `json:"z"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ShapeWallPosition) UnmarshalJSON(data []byte) error {
	type plain ShapeWallPosition
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ShapeWallPosition) MarshalJSON() ([]byte, error) {
	type plain ShapeWallPosition
	return core.EncodeObject(plain(m), m.Extra)
}

// ShapeWallVariant lists the known values. Newer values are kept as they are.
type ShapeWallVariant string

const (
	ShapeWallVariantConcrete     ShapeWallVariant = "concrete"
	ShapeWallVariantDrywall      ShapeWallVariant = "drywall"
	ShapeWallVariantDrywallHeavy ShapeWallVariant = "drywall_heavy"
	ShapeWallVariantGlass        ShapeWallVariant = "glass"
	ShapeWallVariantGlassThin    ShapeWallVariant = "glass_thin"
	ShapeWallVariantBrick        ShapeWallVariant = "brick"
	ShapeWallVariantMetal        ShapeWallVariant = "metal"
	ShapeWallVariantWood         ShapeWallVariant = "wood"
	ShapeWallVariantDoorWood     ShapeWallVariant = "door_wood"
	ShapeWallVariantDoorMetal    ShapeWallVariant = "door_metal"
	ShapeWallVariantDoorGlass    ShapeWallVariant = "door_glass"
	ShapeWallVariantWindow1Pane  ShapeWallVariant = "window_1_pane"
	ShapeWallVariantWindow2Pane  ShapeWallVariant = "window_2_pane"
	ShapeWallVariantWindow3Pane  ShapeWallVariant = "window_3_pane"
	ShapeWallVariantCustom       ShapeWallVariant = "custom"
)

// Switch is an API object.
type Switch struct {
	FloorPlanID string       `json:"floor_plan_id"`
	ID          string       `json:"id"`
	Mac         *string      `json:"mac,omitzero"`
	Model       string       `json:"model"`
	Name        string       `json:"name"`
	Serial      *string      `json:"serial,omitzero"`
	Status      SwitchStatus `json:"status"`
	Type        string       `json:"type"`
	X           float64      `json:"x"`
	Y           float64      `json:"y"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Switch) UnmarshalJSON(data []byte) error {
	type plain Switch
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Switch) MarshalJSON() ([]byte, error) {
	type plain Switch
	if m.Type == "" {
		m.Type = "switch"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SwitchList is an API object.
type SwitchList struct {
	Switches []Switch `json:"switches"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SwitchList) UnmarshalJSON(data []byte) error {
	type plain SwitchList
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SwitchList) MarshalJSON() ([]byte, error) {
	type plain SwitchList
	return core.EncodeObject(plain(m), m.Extra)
}

// SwitchStatus lists the known values. Newer values are kept as they are.
type SwitchStatus string

const (
	SwitchStatusOnline  SwitchStatus = "online"
	SwitchStatusOffline SwitchStatus = "offline"
)

// WallType is an API object.
type WallType struct {
	ID        string `json:"id"`
	Name      string `json:"name"`
	ProjectID string `json:"projectId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WallType) UnmarshalJSON(data []byte) error {
	type plain WallType
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WallType) MarshalJSON() ([]byte, error) {
	type plain WallType
	return core.EncodeObject(plain(m), m.Extra)
}
