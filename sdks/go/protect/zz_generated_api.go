// Code generated from the official UniFi Protect API v7.4.119. DO NOT EDIT.

package protect

import (
	"context"
	"iter"

	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"
)

// AlarmHubsAPI groups the alarm-hubs operations.
type AlarmHubsAPI struct{ transport *core.Transport }

// List calls GET /v1/alarm-hubs.
func (a *AlarmHubsAPI) List(ctx context.Context) ([]LinkStation, error) {
	var result []LinkStation
	req := core.Request{Method: "GET"}
	req.Literal("/v1/alarm-hubs")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Get calls GET /v1/alarm-hubs/{id}.
func (a *AlarmHubsAPI) Get(ctx context.Context, id string) (*LinkStation, error) {
	var result LinkStation
	req := core.Request{Method: "GET"}
	req.Literal("/v1/alarm-hubs/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Patch calls PATCH /v1/alarm-hubs/{id}.
func (a *AlarmHubsAPI) Patch(ctx context.Context, id string, body AlarmHubsPatchRequest) (*LinkStation, error) {
	var result LinkStation
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/alarm-hubs/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// TriggerOutput calls POST /v1/alarm-hubs/{id}/outputs/{outputId}/trigger.
func (a *AlarmHubsAPI) TriggerOutput(ctx context.Context, id string, outputID int64, body *AlarmHubsTriggerOutputRequest) error {
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/alarm-hubs/")
	req.Segment(id)
	req.Literal("/outputs/")
	req.Segment(outputID)
	req.Literal("/trigger")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// AlarmManagerAPI groups the alarm-manager operations.
type AlarmManagerAPI struct{ transport *core.Transport }

// TriggerWebhook calls POST /v1/alarm-manager/webhook/{id}.
func (a *AlarmManagerAPI) TriggerWebhook(ctx context.Context, id string) error {
	req := core.Request{Method: "POST"}
	req.Literal("/v1/alarm-manager/webhook/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// ArmProfilesAPI groups the arm-profiles operations.
type ArmProfilesAPI struct{ transport *core.Transport }

// List calls GET /v1/arm-profiles.
func (a *ArmProfilesAPI) List(ctx context.Context) ([]ArmProfile, error) {
	var result []ArmProfile
	req := core.Request{Method: "GET"}
	req.Literal("/v1/arm-profiles")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Create calls POST /v1/arm-profiles.
func (a *ArmProfilesAPI) Create(ctx context.Context, body ArmProfilesCreateRequest) (*ArmProfile, error) {
	var result ArmProfile
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/arm-profiles")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Disable calls POST /v1/arm-profiles/disable.
func (a *ArmProfilesAPI) Disable(ctx context.Context) error {
	req := core.Request{Method: "POST"}
	req.Literal("/v1/arm-profiles/disable")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// Enable calls POST /v1/arm-profiles/enable.
func (a *ArmProfilesAPI) Enable(ctx context.Context) error {
	req := core.Request{Method: "POST"}
	req.Literal("/v1/arm-profiles/enable")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// PatchSettings calls PATCH /v1/arm-profiles/settings.
func (a *ArmProfilesAPI) PatchSettings(ctx context.Context, body ArmProfilesPatchSettingsRequest) error {
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/arm-profiles/settings")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// Delete calls DELETE /v1/arm-profiles/{id}.
func (a *ArmProfilesAPI) Delete(ctx context.Context, id string) error {
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/arm-profiles/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// Patch calls PATCH /v1/arm-profiles/{id}.
func (a *ArmProfilesAPI) Patch(ctx context.Context, id string, body ArmProfilesPatchRequest) (*ArmProfile, error) {
	var result ArmProfile
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/arm-profiles/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// BridgesAPI groups the bridges operations.
type BridgesAPI struct{ transport *core.Transport }

// List calls GET /v1/bridges.
func (a *BridgesAPI) List(ctx context.Context) ([]Bridge, error) {
	var result []Bridge
	req := core.Request{Method: "GET"}
	req.Literal("/v1/bridges")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Get calls GET /v1/bridges/{id}.
func (a *BridgesAPI) Get(ctx context.Context, id string) (*Bridge, error) {
	var result Bridge
	req := core.Request{Method: "GET"}
	req.Literal("/v1/bridges/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Patch calls PATCH /v1/bridges/{id}.
func (a *BridgesAPI) Patch(ctx context.Context, id string, body BridgesPatchRequest) (*Bridge, error) {
	var result Bridge
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/bridges/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// CamerasDeleteRtspsStreamParams holds the optional and query parameters of Cameras.DeleteRtspsStream.
type CamerasDeleteRtspsStreamParams struct {
	Qualities []ChannelQuality
}

// CamerasGetSnapshotParams holds the optional and query parameters of Cameras.GetSnapshot.
type CamerasGetSnapshotParams struct {
	Channel     *SnapshotChannel
	HighQuality *ForceHighQuality
}

// CamerasAPI groups the cameras operations.
type CamerasAPI struct{ transport *core.Transport }

// List calls GET /v1/cameras.
func (a *CamerasAPI) List(ctx context.Context) ([]Camera, error) {
	var result []Camera
	req := core.Request{Method: "GET"}
	req.Literal("/v1/cameras")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Get calls GET /v1/cameras/{id}.
func (a *CamerasAPI) Get(ctx context.Context, id string) (*Camera, error) {
	var result Camera
	req := core.Request{Method: "GET"}
	req.Literal("/v1/cameras/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Patch calls PATCH /v1/cameras/{id}.
func (a *CamerasAPI) Patch(ctx context.Context, id string, body CamerasPatchRequest) (*Camera, error) {
	var result Camera
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/cameras/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// DisableMicPermanently calls POST /v1/cameras/{id}/disable-mic-permanently.
func (a *CamerasAPI) DisableMicPermanently(ctx context.Context, id string) (*Camera, error) {
	var result Camera
	req := core.Request{Method: "POST"}
	req.Literal("/v1/cameras/")
	req.Segment(id)
	req.Literal("/disable-mic-permanently")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// PtzGoto calls POST /v1/cameras/{id}/ptz/goto/{slot}.
func (a *CamerasAPI) PtzGoto(ctx context.Context, id string, slot string) error {
	req := core.Request{Method: "POST"}
	req.Literal("/v1/cameras/")
	req.Segment(id)
	req.Literal("/ptz/goto/")
	req.Segment(slot)
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// PtzPatrolStart calls POST /v1/cameras/{id}/ptz/patrol/start/{slot}.
func (a *CamerasAPI) PtzPatrolStart(ctx context.Context, id string, slot string) error {
	req := core.Request{Method: "POST"}
	req.Literal("/v1/cameras/")
	req.Segment(id)
	req.Literal("/ptz/patrol/start/")
	req.Segment(slot)
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// PtzPatrolStop calls POST /v1/cameras/{id}/ptz/patrol/stop.
func (a *CamerasAPI) PtzPatrolStop(ctx context.Context, id string) error {
	req := core.Request{Method: "POST"}
	req.Literal("/v1/cameras/")
	req.Segment(id)
	req.Literal("/ptz/patrol/stop")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// DeleteRtspsStream calls DELETE /v1/cameras/{id}/rtsps-stream.
func (a *CamerasAPI) DeleteRtspsStream(ctx context.Context, id string, params *CamerasDeleteRtspsStreamParams) error {
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/cameras/")
	req.Segment(id)
	req.Literal("/rtsps-stream")
	if params != nil {
		req.Query("qualities", params.Qualities)
	}
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// GetRtspsStream calls GET /v1/cameras/{id}/rtsps-stream.
func (a *CamerasAPI) GetRtspsStream(ctx context.Context, id string) (*ExistingRtspsStreams, error) {
	var result ExistingRtspsStreams
	req := core.Request{Method: "GET"}
	req.Literal("/v1/cameras/")
	req.Segment(id)
	req.Literal("/rtsps-stream")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// CreateRtspsStream calls POST /v1/cameras/{id}/rtsps-stream.
func (a *CamerasAPI) CreateRtspsStream(ctx context.Context, id string, body CamerasCreateRtspsStreamRequest) (*CreatedRtspsStreams, error) {
	var result CreatedRtspsStreams
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/cameras/")
	req.Segment(id)
	req.Literal("/rtsps-stream")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// GetSnapshot calls GET /v1/cameras/{id}/snapshot.
func (a *CamerasAPI) GetSnapshot(ctx context.Context, id string, params *CamerasGetSnapshotParams) (*core.Download, error) {
	result := new(core.Download)
	req := core.Request{Method: "GET"}
	req.Binary = true
	req.Literal("/v1/cameras/")
	req.Segment(id)
	req.Literal("/snapshot")
	if params != nil {
		req.Query("channel", params.Channel)
		req.Query("highQuality", params.HighQuality)
	}
	if err := a.transport.Do(ctx, &req, result); err != nil {
		return nil, err
	}
	return result, nil
}

// CreateTalkbackSession calls POST /v1/cameras/{id}/talkback-session.
func (a *CamerasAPI) CreateTalkbackSession(ctx context.Context, id string) (*TalkbackSession, error) {
	var result TalkbackSession
	req := core.Request{Method: "POST"}
	req.Literal("/v1/cameras/")
	req.Segment(id)
	req.Literal("/talkback-session")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// ChimesAPI groups the chimes operations.
type ChimesAPI struct{ transport *core.Transport }

// List calls GET /v1/chimes.
func (a *ChimesAPI) List(ctx context.Context) ([]Chime, error) {
	var result []Chime
	req := core.Request{Method: "GET"}
	req.Literal("/v1/chimes")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Get calls GET /v1/chimes/{id}.
func (a *ChimesAPI) Get(ctx context.Context, id string) (*Chime, error) {
	var result Chime
	req := core.Request{Method: "GET"}
	req.Literal("/v1/chimes/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Patch calls PATCH /v1/chimes/{id}.
func (a *ChimesAPI) Patch(ctx context.Context, id string, body ChimesPatchRequest) (*Chime, error) {
	var result Chime
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/chimes/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// ExternalArmProfilesAPI groups the external-arm-profiles operations.
type ExternalArmProfilesAPI struct{ transport *core.Transport }

// List calls GET /v1/external/arm-profiles.
func (a *ExternalArmProfilesAPI) List(ctx context.Context) ([]ExternalArmProfile, error) {
	var result []ExternalArmProfile
	req := core.Request{Method: "GET"}
	req.Literal("/v1/external/arm-profiles")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Create calls POST /v1/external/arm-profiles.
func (a *ExternalArmProfilesAPI) Create(ctx context.Context, body ExternalArmProfileRequest) (*ExternalArmProfile, error) {
	var result ExternalArmProfile
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/external/arm-profiles")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Delete calls DELETE /v1/external/arm-profiles/{id}.
func (a *ExternalArmProfilesAPI) Delete(ctx context.Context, id string) error {
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/external/arm-profiles/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// Get calls GET /v1/external/arm-profiles/{id}.
func (a *ExternalArmProfilesAPI) Get(ctx context.Context, id string) (*ExternalArmProfile, error) {
	var result ExternalArmProfile
	req := core.Request{Method: "GET"}
	req.Literal("/v1/external/arm-profiles/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Patch calls PATCH /v1/external/arm-profiles/{id}.
func (a *ExternalArmProfilesAPI) Patch(ctx context.Context, id string, body ExternalArmProfilePatch) (*ExternalArmProfile, error) {
	var result ExternalArmProfile
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/external/arm-profiles/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Arm calls POST /v1/external/arm-profiles/{id}/actions/arm.
func (a *ExternalArmProfilesAPI) Arm(ctx context.Context, id string) (*ExternalArmProfile, error) {
	var result ExternalArmProfile
	req := core.Request{Method: "POST"}
	req.Literal("/v1/external/arm-profiles/")
	req.Segment(id)
	req.Literal("/actions/arm")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Disarm calls POST /v1/external/arm-profiles/{id}/actions/disarm.
func (a *ExternalArmProfilesAPI) Disarm(ctx context.Context, id string) (*ExternalArmProfile, error) {
	var result ExternalArmProfile
	req := core.Request{Method: "POST"}
	req.Literal("/v1/external/arm-profiles/")
	req.Segment(id)
	req.Literal("/actions/disarm")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// FilesAPI groups the files operations.
type FilesAPI struct{ transport *core.Transport }

// List calls GET /v1/files/{fileType}.
func (a *FilesAPI) List(ctx context.Context, fileType AssetFileType) ([]FileSchema, error) {
	var result []FileSchema
	req := core.Request{Method: "GET"}
	req.Literal("/v1/files/")
	req.Segment(fileType)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Upload calls POST /v1/files/{fileType}.
func (a *FilesAPI) Upload(ctx context.Context, fileType AssetFileType, body *core.Upload) (*FileSchema, error) {
	var result FileSchema
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/files/")
	req.Segment(fileType)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// FobsAPI groups the fobs operations.
type FobsAPI struct{ transport *core.Transport }

// List calls GET /v1/fobs.
func (a *FobsAPI) List(ctx context.Context) ([]Fob, error) {
	var result []Fob
	req := core.Request{Method: "GET"}
	req.Literal("/v1/fobs")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Get calls GET /v1/fobs/{id}.
func (a *FobsAPI) Get(ctx context.Context, id string) (*Fob, error) {
	var result Fob
	req := core.Request{Method: "GET"}
	req.Literal("/v1/fobs/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Patch calls PATCH /v1/fobs/{id}.
func (a *FobsAPI) Patch(ctx context.Context, id string, body FobsPatchRequest) (*Fob, error) {
	var result Fob
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/fobs/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// LightsAPI groups the lights operations.
type LightsAPI struct{ transport *core.Transport }

// List calls GET /v1/lights.
func (a *LightsAPI) List(ctx context.Context) ([]Light, error) {
	var result []Light
	req := core.Request{Method: "GET"}
	req.Literal("/v1/lights")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Get calls GET /v1/lights/{id}.
func (a *LightsAPI) Get(ctx context.Context, id string) (*Light, error) {
	var result Light
	req := core.Request{Method: "GET"}
	req.Literal("/v1/lights/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Patch calls PATCH /v1/lights/{id}.
func (a *LightsAPI) Patch(ctx context.Context, id string, body LightsPatchRequest) (*Light, error) {
	var result Light
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/lights/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// LinkStationsAPI groups the link-stations operations.
type LinkStationsAPI struct{ transport *core.Transport }

// List calls GET /v1/link-stations.
func (a *LinkStationsAPI) List(ctx context.Context) ([]LinkStation, error) {
	var result []LinkStation
	req := core.Request{Method: "GET"}
	req.Literal("/v1/link-stations")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Get calls GET /v1/link-stations/{id}.
func (a *LinkStationsAPI) Get(ctx context.Context, id string) (*LinkStation, error) {
	var result LinkStation
	req := core.Request{Method: "GET"}
	req.Literal("/v1/link-stations/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Patch calls PATCH /v1/link-stations/{id}.
func (a *LinkStationsAPI) Patch(ctx context.Context, id string, body LinkStationsPatchRequest) (*LinkStation, error) {
	var result LinkStation
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/link-stations/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// LiveviewsAPI groups the liveviews operations.
type LiveviewsAPI struct{ transport *core.Transport }

// List calls GET /v1/liveviews.
func (a *LiveviewsAPI) List(ctx context.Context) ([]Liveview, error) {
	var result []Liveview
	req := core.Request{Method: "GET"}
	req.Literal("/v1/liveviews")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Create calls POST /v1/liveviews.
func (a *LiveviewsAPI) Create(ctx context.Context, body Liveview) (*Liveview, error) {
	var result Liveview
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/liveviews")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Get calls GET /v1/liveviews/{id}.
func (a *LiveviewsAPI) Get(ctx context.Context, id string) (*Liveview, error) {
	var result Liveview
	req := core.Request{Method: "GET"}
	req.Literal("/v1/liveviews/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Patch calls PATCH /v1/liveviews/{id}.
func (a *LiveviewsAPI) Patch(ctx context.Context, id string, body Liveview) (*Liveview, error) {
	var result Liveview
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/liveviews/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// MetaAPI groups the meta operations.
type MetaAPI struct{ transport *core.Transport }

// GetInfo calls GET /v1/meta/info.
func (a *MetaAPI) GetInfo(ctx context.Context) (*GetMetaInfoResponse, error) {
	var result GetMetaInfoResponse
	req := core.Request{Method: "GET"}
	req.Literal("/v1/meta/info")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// NvrsAPI groups the nvrs operations.
type NvrsAPI struct{ transport *core.Transport }

// Get calls GET /v1/nvrs.
func (a *NvrsAPI) Get(ctx context.Context) (*Nvr, error) {
	var result Nvr
	req := core.Request{Method: "GET"}
	req.Literal("/v1/nvrs")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// PosAPI groups the pos operations.
type PosAPI struct{ transport *core.Transport }

// CreateTransaction calls POST /v1/pos/cameras/{id}/transactions.
func (a *PosAPI) CreateTransaction(ctx context.Context, id string, body PosTransactionRequest) (*PosTransactionResponse, error) {
	var result PosTransactionResponse
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/pos/cameras/")
	req.Segment(id)
	req.Literal("/transactions")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// RelaysAPI groups the relays operations.
type RelaysAPI struct{ transport *core.Transport }

// List calls GET /v1/relays.
func (a *RelaysAPI) List(ctx context.Context) ([]Relay, error) {
	var result []Relay
	req := core.Request{Method: "GET"}
	req.Literal("/v1/relays")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Get calls GET /v1/relays/{id}.
func (a *RelaysAPI) Get(ctx context.Context, id string) (*Relay, error) {
	var result Relay
	req := core.Request{Method: "GET"}
	req.Literal("/v1/relays/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Patch calls PATCH /v1/relays/{id}.
func (a *RelaysAPI) Patch(ctx context.Context, id string, body RelaysPatchRequest) (*Relay, error) {
	var result Relay
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/relays/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// ActivateOutput calls POST /v1/relays/{id}/outputs/{outputId}/activate.
func (a *RelaysAPI) ActivateOutput(ctx context.Context, id string, outputID int64, body *RelaysActivateOutputRequest) error {
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/relays/")
	req.Segment(id)
	req.Literal("/outputs/")
	req.Segment(outputID)
	req.Literal("/activate")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// SensorsAPI groups the sensors operations.
type SensorsAPI struct{ transport *core.Transport }

// List calls GET /v1/sensors.
func (a *SensorsAPI) List(ctx context.Context) ([]Sensor, error) {
	var result []Sensor
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sensors")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Get calls GET /v1/sensors/{id}.
func (a *SensorsAPI) Get(ctx context.Context, id string) (*Sensor, error) {
	var result Sensor
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sensors/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Patch calls PATCH /v1/sensors/{id}.
func (a *SensorsAPI) Patch(ctx context.Context, id string, body SensorsPatchRequest) (*Sensor, error) {
	var result Sensor
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/sensors/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// SirensAPI groups the sirens operations.
type SirensAPI struct{ transport *core.Transport }

// List calls GET /v1/sirens.
func (a *SirensAPI) List(ctx context.Context) ([]Siren, error) {
	var result []Siren
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sirens")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Get calls GET /v1/sirens/{id}.
func (a *SirensAPI) Get(ctx context.Context, id string) (*Siren, error) {
	var result Siren
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sirens/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Patch calls PATCH /v1/sirens/{id}.
func (a *SirensAPI) Patch(ctx context.Context, id string, body SirensPatchRequest) (*Siren, error) {
	var result Siren
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/sirens/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Play calls POST /v1/sirens/{id}/play.
func (a *SirensAPI) Play(ctx context.Context, id string, body *SirensPlayRequest) error {
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/sirens/")
	req.Segment(id)
	req.Literal("/play")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// Stop calls POST /v1/sirens/{id}/stop.
func (a *SirensAPI) Stop(ctx context.Context, id string) error {
	req := core.Request{Method: "POST"}
	req.Literal("/v1/sirens/")
	req.Segment(id)
	req.Literal("/stop")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// TestSound calls POST /v1/sirens/{id}/test-sound.
func (a *SirensAPI) TestSound(ctx context.Context, id string, body *SirensTestSoundRequest) error {
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/sirens/")
	req.Segment(id)
	req.Literal("/test-sound")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// SpeakersAPI groups the speakers operations.
type SpeakersAPI struct{ transport *core.Transport }

// List calls GET /v1/speakers.
func (a *SpeakersAPI) List(ctx context.Context) ([]Speaker, error) {
	var result []Speaker
	req := core.Request{Method: "GET"}
	req.Literal("/v1/speakers")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Get calls GET /v1/speakers/{id}.
func (a *SpeakersAPI) Get(ctx context.Context, id string) (*Speaker, error) {
	var result Speaker
	req := core.Request{Method: "GET"}
	req.Literal("/v1/speakers/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Patch calls PATCH /v1/speakers/{id}.
func (a *SpeakersAPI) Patch(ctx context.Context, id string, body SpeakersPatchRequest) (*Speaker, error) {
	var result Speaker
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/speakers/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// StopSiren calls POST /v1/speakers/{id}/stop-siren.
func (a *SpeakersAPI) StopSiren(ctx context.Context, id string) error {
	req := core.Request{Method: "POST"}
	req.Literal("/v1/speakers/")
	req.Segment(id)
	req.Literal("/stop-siren")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// TestSound calls POST /v1/speakers/{id}/test-sound.
func (a *SpeakersAPI) TestSound(ctx context.Context, id string, body *SpeakersTestSoundRequest) error {
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/speakers/")
	req.Segment(id)
	req.Literal("/test-sound")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// SubscribeUpdatesParams holds the optional and query parameters of Subscribe.Updates.
type SubscribeUpdatesParams struct {
	ModelKeys []string
}

// SubscribeAPI groups the subscribe operations.
type SubscribeAPI struct{ transport *core.Transport }

// Devices connects to GET /v1/subscribe/devices and yields events until ctx ends or the caller stops.
func (a *SubscribeAPI) Devices(ctx context.Context) iter.Seq2[DeviceEvent, error] {
	var req core.Request
	req.Literal("/v1/subscribe/devices")
	return core.Stream[DeviceEvent](ctx, a.transport, &req)
}

// Events connects to GET /v1/subscribe/events and yields events until ctx ends or the caller stops.
func (a *SubscribeAPI) Events(ctx context.Context) iter.Seq2[GetSubscribeEventsResponse, error] {
	var req core.Request
	req.Literal("/v1/subscribe/events")
	return core.Stream[GetSubscribeEventsResponse](ctx, a.transport, &req)
}

// Updates connects to GET /v1/subscribe/updates and yields events until ctx ends or the caller stops.
func (a *SubscribeAPI) Updates(ctx context.Context, params *SubscribeUpdatesParams) iter.Seq2[ModelUpdateEvent, error] {
	var req core.Request
	req.Literal("/v1/subscribe/updates")
	if params != nil {
		req.Query("modelKeys", params.ModelKeys)
	}
	return core.Stream[ModelUpdateEvent](ctx, a.transport, &req)
}

// UlpUsersAPI groups the ulp-users operations.
type UlpUsersAPI struct{ transport *core.Transport }

// List calls GET /v1/ulp-users.
func (a *UlpUsersAPI) List(ctx context.Context) ([]UlpUser, error) {
	var result []UlpUser
	req := core.Request{Method: "GET"}
	req.Literal("/v1/ulp-users")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Get calls GET /v1/ulp-users/{id}.
func (a *UlpUsersAPI) Get(ctx context.Context, id string) (*UlpUser, error) {
	var result UlpUser
	req := core.Request{Method: "GET"}
	req.Literal("/v1/ulp-users/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// UsersAPI groups the users operations.
type UsersAPI struct{ transport *core.Transport }

// List calls GET /v1/users.
func (a *UsersAPI) List(ctx context.Context) ([]User, error) {
	var result []User
	req := core.Request{Method: "GET"}
	req.Literal("/v1/users")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Get calls GET /v1/users/{id}.
func (a *UsersAPI) Get(ctx context.Context, id string) (*User, error) {
	var result User
	req := core.Request{Method: "GET"}
	req.Literal("/v1/users/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// ViewersAPI groups the viewers operations.
type ViewersAPI struct{ transport *core.Transport }

// List calls GET /v1/viewers.
func (a *ViewersAPI) List(ctx context.Context) ([]Viewer, error) {
	var result []Viewer
	req := core.Request{Method: "GET"}
	req.Literal("/v1/viewers")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return result, nil
}

// Get calls GET /v1/viewers/{id}.
func (a *ViewersAPI) Get(ctx context.Context, id string) (*Viewer, error) {
	var result Viewer
	req := core.Request{Method: "GET"}
	req.Literal("/v1/viewers/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Patch calls PATCH /v1/viewers/{id}.
func (a *ViewersAPI) Patch(ctx context.Context, id string, body ViewersPatchRequest) (*Viewer, error) {
	var result Viewer
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/viewers/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// API is every documented Protect operation, grouped by resource.
type API struct {
	AlarmHubs           *AlarmHubsAPI
	AlarmManager        *AlarmManagerAPI
	ArmProfiles         *ArmProfilesAPI
	Bridges             *BridgesAPI
	Cameras             *CamerasAPI
	Chimes              *ChimesAPI
	ExternalArmProfiles *ExternalArmProfilesAPI
	Files               *FilesAPI
	Fobs                *FobsAPI
	Lights              *LightsAPI
	LinkStations        *LinkStationsAPI
	Liveviews           *LiveviewsAPI
	Meta                *MetaAPI
	Nvrs                *NvrsAPI
	Pos                 *PosAPI
	Relays              *RelaysAPI
	Sensors             *SensorsAPI
	Sirens              *SirensAPI
	Speakers            *SpeakersAPI
	Subscribe           *SubscribeAPI
	UlpUsers            *UlpUsersAPI
	Users               *UsersAPI
	Viewers             *ViewersAPI
}

func newAPI(transport *core.Transport) API {
	return API{
		AlarmHubs:           &AlarmHubsAPI{transport},
		AlarmManager:        &AlarmManagerAPI{transport},
		ArmProfiles:         &ArmProfilesAPI{transport},
		Bridges:             &BridgesAPI{transport},
		Cameras:             &CamerasAPI{transport},
		Chimes:              &ChimesAPI{transport},
		ExternalArmProfiles: &ExternalArmProfilesAPI{transport},
		Files:               &FilesAPI{transport},
		Fobs:                &FobsAPI{transport},
		Lights:              &LightsAPI{transport},
		LinkStations:        &LinkStationsAPI{transport},
		Liveviews:           &LiveviewsAPI{transport},
		Meta:                &MetaAPI{transport},
		Nvrs:                &NvrsAPI{transport},
		Pos:                 &PosAPI{transport},
		Relays:              &RelaysAPI{transport},
		Sensors:             &SensorsAPI{transport},
		Sirens:              &SirensAPI{transport},
		Speakers:            &SpeakersAPI{transport},
		Subscribe:           &SubscribeAPI{transport},
		UlpUsers:            &UlpUsersAPI{transport},
		Users:               &UsersAPI{transport},
		Viewers:             &ViewersAPI{transport},
	}
}
