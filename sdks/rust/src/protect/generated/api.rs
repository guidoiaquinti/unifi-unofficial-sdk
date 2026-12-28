// Code generated from the official UniFi Protect API v7.4.119. DO NOT EDIT.

use futures_util::stream::BoxStream;
use reqwest::Method;

use super::models::*;
use crate::core::{Download, Request, Result, Transport, Upload};

/// The alarm-hubs operations.
#[derive(Clone, Copy, Debug)]
pub struct AlarmHubsApi<'a> {
    transport: &'a Transport,
}

impl<'a> AlarmHubsApi<'a> {
    /// GET /v1/alarm-hubs
    pub async fn list(&self) -> Result<Vec<LinkStation>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/alarm-hubs");
        self.transport.fetch(request).await
    }

    /// GET /v1/alarm-hubs/{id}
    pub async fn get(&self, id: &str) -> Result<LinkStation> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/alarm-hubs/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/alarm-hubs/{id}
    pub async fn patch(&self, id: &str, body: &AlarmHubsPatchRequest) -> Result<LinkStation> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/alarm-hubs/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// POST /v1/alarm-hubs/{id}/outputs/{outputId}/trigger
    pub async fn trigger_output(
        &self,
        id: &str,
        output_id: i64,
        body: Option<&AlarmHubsTriggerOutputRequest>,
    ) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/alarm-hubs/");
        request.segment(id)?;
        request.literal("/outputs/");
        request.segment(output_id)?;
        request.literal("/trigger");
        if let Some(body) = body {
            request.json(body)?;
        }
        self.transport.execute(request).await
    }
}

/// The alarm-manager operations.
#[derive(Clone, Copy, Debug)]
pub struct AlarmManagerApi<'a> {
    transport: &'a Transport,
}

impl<'a> AlarmManagerApi<'a> {
    /// POST /v1/alarm-manager/webhook/{id}
    pub async fn trigger_webhook(&self, id: &str) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/alarm-manager/webhook/");
        request.segment(id)?;
        self.transport.execute(request).await
    }
}

/// The arm-profiles operations.
#[derive(Clone, Copy, Debug)]
pub struct ArmProfilesApi<'a> {
    transport: &'a Transport,
}

impl<'a> ArmProfilesApi<'a> {
    /// GET /v1/arm-profiles
    pub async fn list(&self) -> Result<Vec<ArmProfile>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/arm-profiles");
        self.transport.fetch(request).await
    }

    /// POST /v1/arm-profiles
    pub async fn create(&self, body: &ArmProfilesCreateRequest) -> Result<ArmProfile> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/arm-profiles");
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// POST /v1/arm-profiles/disable
    pub async fn disable(&self) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/arm-profiles/disable");
        self.transport.execute(request).await
    }

    /// POST /v1/arm-profiles/enable
    pub async fn enable(&self) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/arm-profiles/enable");
        self.transport.execute(request).await
    }

    /// PATCH /v1/arm-profiles/settings
    pub async fn patch_settings(&self, body: &ArmProfilesPatchSettingsRequest) -> Result<()> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/arm-profiles/settings");
        request.json(body)?;
        self.transport.execute(request).await
    }

    /// DELETE /v1/arm-profiles/{id}
    pub async fn delete(&self, id: &str) -> Result<()> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/arm-profiles/");
        request.segment(id)?;
        self.transport.execute(request).await
    }

    /// PATCH /v1/arm-profiles/{id}
    pub async fn patch(&self, id: &str, body: &ArmProfilesPatchRequest) -> Result<ArmProfile> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/arm-profiles/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// The bridges operations.
#[derive(Clone, Copy, Debug)]
pub struct BridgesApi<'a> {
    transport: &'a Transport,
}

impl<'a> BridgesApi<'a> {
    /// GET /v1/bridges
    pub async fn list(&self) -> Result<Vec<Bridge>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/bridges");
        self.transport.fetch(request).await
    }

    /// GET /v1/bridges/{id}
    pub async fn get(&self, id: &str) -> Result<Bridge> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/bridges/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/bridges/{id}
    pub async fn patch(&self, id: &str, body: &BridgesPatchRequest) -> Result<Bridge> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/bridges/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// Parameters of `cameras().delete_rtsps_stream`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct CamerasDeleteRtspsStreamParams {
    pub qualities: Vec<ChannelQuality>,
}

impl CamerasDeleteRtspsStreamParams {
    pub fn qualities(mut self, value: Vec<ChannelQuality>) -> Self {
        self.qualities = value;
        self
    }
}

/// Parameters of `cameras().get_snapshot`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct CamerasGetSnapshotParams {
    pub channel: Option<SnapshotChannel>,
    pub high_quality: Option<ForceHighQuality>,
}

impl CamerasGetSnapshotParams {
    pub fn channel(mut self, value: SnapshotChannel) -> Self {
        self.channel = Some(value);
        self
    }
    pub fn high_quality(mut self, value: ForceHighQuality) -> Self {
        self.high_quality = Some(value);
        self
    }
}

/// The cameras operations.
#[derive(Clone, Copy, Debug)]
pub struct CamerasApi<'a> {
    transport: &'a Transport,
}

impl<'a> CamerasApi<'a> {
    /// GET /v1/cameras
    pub async fn list(&self) -> Result<Vec<Camera>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/cameras");
        self.transport.fetch(request).await
    }

    /// GET /v1/cameras/{id}
    pub async fn get(&self, id: &str) -> Result<Camera> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/cameras/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/cameras/{id}
    pub async fn patch(&self, id: &str, body: &CamerasPatchRequest) -> Result<Camera> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/cameras/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// POST /v1/cameras/{id}/disable-mic-permanently
    pub async fn disable_mic_permanently(&self, id: &str) -> Result<Camera> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/cameras/");
        request.segment(id)?;
        request.literal("/disable-mic-permanently");
        self.transport.fetch(request).await
    }

    /// POST /v1/cameras/{id}/ptz/goto/{slot}
    pub async fn ptz_goto(&self, id: &str, slot: &str) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/cameras/");
        request.segment(id)?;
        request.literal("/ptz/goto/");
        request.segment(slot)?;
        self.transport.execute(request).await
    }

    /// POST /v1/cameras/{id}/ptz/patrol/start/{slot}
    pub async fn ptz_patrol_start(&self, id: &str, slot: &str) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/cameras/");
        request.segment(id)?;
        request.literal("/ptz/patrol/start/");
        request.segment(slot)?;
        self.transport.execute(request).await
    }

    /// POST /v1/cameras/{id}/ptz/patrol/stop
    pub async fn ptz_patrol_stop(&self, id: &str) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/cameras/");
        request.segment(id)?;
        request.literal("/ptz/patrol/stop");
        self.transport.execute(request).await
    }

    /// DELETE /v1/cameras/{id}/rtsps-stream
    pub async fn delete_rtsps_stream(
        &self,
        id: &str,
        params: CamerasDeleteRtspsStreamParams,
    ) -> Result<()> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/cameras/");
        request.segment(id)?;
        request.literal("/rtsps-stream");
        request.query("qualities", &params.qualities);
        self.transport.execute(request).await
    }

    /// GET /v1/cameras/{id}/rtsps-stream
    pub async fn get_rtsps_stream(&self, id: &str) -> Result<ExistingRtspsStreams> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/cameras/");
        request.segment(id)?;
        request.literal("/rtsps-stream");
        self.transport.fetch(request).await
    }

    /// POST /v1/cameras/{id}/rtsps-stream
    pub async fn create_rtsps_stream(
        &self,
        id: &str,
        body: &CamerasCreateRtspsStreamRequest,
    ) -> Result<CreatedRtspsStreams> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/cameras/");
        request.segment(id)?;
        request.literal("/rtsps-stream");
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// GET /v1/cameras/{id}/snapshot
    pub async fn get_snapshot(
        &self,
        id: &str,
        params: CamerasGetSnapshotParams,
    ) -> Result<Download> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/cameras/");
        request.segment(id)?;
        request.literal("/snapshot");
        request.query("channel", &params.channel);
        request.query("highQuality", &params.high_quality);
        self.transport.download(request).await
    }

    /// POST /v1/cameras/{id}/talkback-session
    pub async fn create_talkback_session(&self, id: &str) -> Result<TalkbackSession> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/cameras/");
        request.segment(id)?;
        request.literal("/talkback-session");
        self.transport.fetch(request).await
    }
}

/// The chimes operations.
#[derive(Clone, Copy, Debug)]
pub struct ChimesApi<'a> {
    transport: &'a Transport,
}

impl<'a> ChimesApi<'a> {
    /// GET /v1/chimes
    pub async fn list(&self) -> Result<Vec<Chime>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/chimes");
        self.transport.fetch(request).await
    }

    /// GET /v1/chimes/{id}
    pub async fn get(&self, id: &str) -> Result<Chime> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/chimes/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/chimes/{id}
    pub async fn patch(&self, id: &str, body: &ChimesPatchRequest) -> Result<Chime> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/chimes/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// The external-arm-profiles operations.
#[derive(Clone, Copy, Debug)]
pub struct ExternalArmProfilesApi<'a> {
    transport: &'a Transport,
}

impl<'a> ExternalArmProfilesApi<'a> {
    /// GET /v1/external/arm-profiles
    pub async fn list(&self) -> Result<Vec<ExternalArmProfile>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/external/arm-profiles");
        self.transport.fetch(request).await
    }

    /// POST /v1/external/arm-profiles
    pub async fn create(&self, body: &ExternalArmProfileRequest) -> Result<ExternalArmProfile> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/external/arm-profiles");
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// DELETE /v1/external/arm-profiles/{id}
    pub async fn delete(&self, id: &str) -> Result<()> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/external/arm-profiles/");
        request.segment(id)?;
        self.transport.execute(request).await
    }

    /// GET /v1/external/arm-profiles/{id}
    pub async fn get(&self, id: &str) -> Result<ExternalArmProfile> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/external/arm-profiles/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/external/arm-profiles/{id}
    pub async fn patch(
        &self,
        id: &str,
        body: &ExternalArmProfilePatch,
    ) -> Result<ExternalArmProfile> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/external/arm-profiles/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// POST /v1/external/arm-profiles/{id}/actions/arm
    pub async fn arm(&self, id: &str) -> Result<ExternalArmProfile> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/external/arm-profiles/");
        request.segment(id)?;
        request.literal("/actions/arm");
        self.transport.fetch(request).await
    }

    /// POST /v1/external/arm-profiles/{id}/actions/disarm
    pub async fn disarm(&self, id: &str) -> Result<ExternalArmProfile> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/external/arm-profiles/");
        request.segment(id)?;
        request.literal("/actions/disarm");
        self.transport.fetch(request).await
    }
}

/// The files operations.
#[derive(Clone, Copy, Debug)]
pub struct FilesApi<'a> {
    transport: &'a Transport,
}

impl<'a> FilesApi<'a> {
    /// GET /v1/files/{fileType}
    pub async fn list(&self, file_type: &AssetFileType) -> Result<Vec<FileSchema>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/files/");
        request.segment(file_type)?;
        self.transport.fetch(request).await
    }

    /// POST /v1/files/{fileType}
    pub async fn upload(
        &self,
        file_type: &AssetFileType,
        body: Option<Upload>,
    ) -> Result<FileSchema> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/files/");
        request.segment(file_type)?;
        if let Some(body) = body {
            request.upload(body);
        }
        self.transport.fetch(request).await
    }
}

/// The fobs operations.
#[derive(Clone, Copy, Debug)]
pub struct FobsApi<'a> {
    transport: &'a Transport,
}

impl<'a> FobsApi<'a> {
    /// GET /v1/fobs
    pub async fn list(&self) -> Result<Vec<Fob>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/fobs");
        self.transport.fetch(request).await
    }

    /// GET /v1/fobs/{id}
    pub async fn get(&self, id: &str) -> Result<Fob> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/fobs/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/fobs/{id}
    pub async fn patch(&self, id: &str, body: &FobsPatchRequest) -> Result<Fob> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/fobs/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// The lights operations.
#[derive(Clone, Copy, Debug)]
pub struct LightsApi<'a> {
    transport: &'a Transport,
}

impl<'a> LightsApi<'a> {
    /// GET /v1/lights
    pub async fn list(&self) -> Result<Vec<Light>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/lights");
        self.transport.fetch(request).await
    }

    /// GET /v1/lights/{id}
    pub async fn get(&self, id: &str) -> Result<Light> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/lights/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/lights/{id}
    pub async fn patch(&self, id: &str, body: &LightsPatchRequest) -> Result<Light> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/lights/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// The link-stations operations.
#[derive(Clone, Copy, Debug)]
pub struct LinkStationsApi<'a> {
    transport: &'a Transport,
}

impl<'a> LinkStationsApi<'a> {
    /// GET /v1/link-stations
    pub async fn list(&self) -> Result<Vec<LinkStation>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/link-stations");
        self.transport.fetch(request).await
    }

    /// GET /v1/link-stations/{id}
    pub async fn get(&self, id: &str) -> Result<LinkStation> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/link-stations/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/link-stations/{id}
    pub async fn patch(&self, id: &str, body: &LinkStationsPatchRequest) -> Result<LinkStation> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/link-stations/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// The liveviews operations.
#[derive(Clone, Copy, Debug)]
pub struct LiveviewsApi<'a> {
    transport: &'a Transport,
}

impl<'a> LiveviewsApi<'a> {
    /// GET /v1/liveviews
    pub async fn list(&self) -> Result<Vec<Liveview>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/liveviews");
        self.transport.fetch(request).await
    }

    /// POST /v1/liveviews
    pub async fn create(&self, body: &Liveview) -> Result<Liveview> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/liveviews");
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// GET /v1/liveviews/{id}
    pub async fn get(&self, id: &str) -> Result<Liveview> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/liveviews/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/liveviews/{id}
    pub async fn patch(&self, id: &str, body: &Liveview) -> Result<Liveview> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/liveviews/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// The meta operations.
#[derive(Clone, Copy, Debug)]
pub struct MetaApi<'a> {
    transport: &'a Transport,
}

impl<'a> MetaApi<'a> {
    /// GET /v1/meta/info
    pub async fn get_info(&self) -> Result<GetMetaInfoResponse> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/meta/info");
        self.transport.fetch(request).await
    }
}

/// The nvrs operations.
#[derive(Clone, Copy, Debug)]
pub struct NvrsApi<'a> {
    transport: &'a Transport,
}

impl<'a> NvrsApi<'a> {
    /// GET /v1/nvrs
    pub async fn get(&self) -> Result<Nvr> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/nvrs");
        self.transport.fetch(request).await
    }
}

/// The pos operations.
#[derive(Clone, Copy, Debug)]
pub struct PosApi<'a> {
    transport: &'a Transport,
}

impl<'a> PosApi<'a> {
    /// POST /v1/pos/cameras/{id}/transactions
    pub async fn create_transaction(
        &self,
        id: &str,
        body: &PosTransactionRequest,
    ) -> Result<PosTransactionResponse> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/pos/cameras/");
        request.segment(id)?;
        request.literal("/transactions");
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// The relays operations.
#[derive(Clone, Copy, Debug)]
pub struct RelaysApi<'a> {
    transport: &'a Transport,
}

impl<'a> RelaysApi<'a> {
    /// GET /v1/relays
    pub async fn list(&self) -> Result<Vec<Relay>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/relays");
        self.transport.fetch(request).await
    }

    /// GET /v1/relays/{id}
    pub async fn get(&self, id: &str) -> Result<Relay> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/relays/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/relays/{id}
    pub async fn patch(&self, id: &str, body: &RelaysPatchRequest) -> Result<Relay> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/relays/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// POST /v1/relays/{id}/outputs/{outputId}/activate
    pub async fn activate_output(
        &self,
        id: &str,
        output_id: i64,
        body: Option<&RelaysActivateOutputRequest>,
    ) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/relays/");
        request.segment(id)?;
        request.literal("/outputs/");
        request.segment(output_id)?;
        request.literal("/activate");
        if let Some(body) = body {
            request.json(body)?;
        }
        self.transport.execute(request).await
    }
}

/// The sensors operations.
#[derive(Clone, Copy, Debug)]
pub struct SensorsApi<'a> {
    transport: &'a Transport,
}

impl<'a> SensorsApi<'a> {
    /// GET /v1/sensors
    pub async fn list(&self) -> Result<Vec<Sensor>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sensors");
        self.transport.fetch(request).await
    }

    /// GET /v1/sensors/{id}
    pub async fn get(&self, id: &str) -> Result<Sensor> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sensors/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/sensors/{id}
    pub async fn patch(&self, id: &str, body: &SensorsPatchRequest) -> Result<Sensor> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/sensors/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// The sirens operations.
#[derive(Clone, Copy, Debug)]
pub struct SirensApi<'a> {
    transport: &'a Transport,
}

impl<'a> SirensApi<'a> {
    /// GET /v1/sirens
    pub async fn list(&self) -> Result<Vec<Siren>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sirens");
        self.transport.fetch(request).await
    }

    /// GET /v1/sirens/{id}
    pub async fn get(&self, id: &str) -> Result<Siren> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sirens/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/sirens/{id}
    pub async fn patch(&self, id: &str, body: &SirensPatchRequest) -> Result<Siren> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/sirens/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// POST /v1/sirens/{id}/play
    pub async fn play(&self, id: &str, body: Option<&SirensPlayRequest>) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sirens/");
        request.segment(id)?;
        request.literal("/play");
        if let Some(body) = body {
            request.json(body)?;
        }
        self.transport.execute(request).await
    }

    /// POST /v1/sirens/{id}/stop
    pub async fn stop(&self, id: &str) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sirens/");
        request.segment(id)?;
        request.literal("/stop");
        self.transport.execute(request).await
    }

    /// POST /v1/sirens/{id}/test-sound
    pub async fn test_sound(&self, id: &str, body: Option<&SirensTestSoundRequest>) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sirens/");
        request.segment(id)?;
        request.literal("/test-sound");
        if let Some(body) = body {
            request.json(body)?;
        }
        self.transport.execute(request).await
    }
}

/// The speakers operations.
#[derive(Clone, Copy, Debug)]
pub struct SpeakersApi<'a> {
    transport: &'a Transport,
}

impl<'a> SpeakersApi<'a> {
    /// GET /v1/speakers
    pub async fn list(&self) -> Result<Vec<Speaker>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/speakers");
        self.transport.fetch(request).await
    }

    /// GET /v1/speakers/{id}
    pub async fn get(&self, id: &str) -> Result<Speaker> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/speakers/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/speakers/{id}
    pub async fn patch(&self, id: &str, body: &SpeakersPatchRequest) -> Result<Speaker> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/speakers/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// POST /v1/speakers/{id}/stop-siren
    pub async fn stop_siren(&self, id: &str) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/speakers/");
        request.segment(id)?;
        request.literal("/stop-siren");
        self.transport.execute(request).await
    }

    /// POST /v1/speakers/{id}/test-sound
    pub async fn test_sound(
        &self,
        id: &str,
        body: Option<&SpeakersTestSoundRequest>,
    ) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/speakers/");
        request.segment(id)?;
        request.literal("/test-sound");
        if let Some(body) = body {
            request.json(body)?;
        }
        self.transport.execute(request).await
    }
}

/// Parameters of `subscribe().updates`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct SubscribeUpdatesParams {
    pub model_keys: Vec<String>,
}

impl SubscribeUpdatesParams {
    pub fn model_keys(mut self, value: Vec<String>) -> Self {
        self.model_keys = value;
        self
    }
}

/// The subscribe operations.
#[derive(Clone, Copy, Debug)]
pub struct SubscribeApi<'a> {
    transport: &'a Transport,
}

impl<'a> SubscribeApi<'a> {
    /// GET /v1/subscribe/devices
    pub fn devices(self) -> BoxStream<'a, Result<DeviceEvent>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/subscribe/devices");
        crate::core::open_stream(self.transport, request)
    }

    /// GET /v1/subscribe/events
    pub fn events(self) -> BoxStream<'a, Result<GetSubscribeEventsResponse>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/subscribe/events");
        crate::core::open_stream(self.transport, request)
    }

    /// GET /v1/subscribe/updates
    pub fn updates(
        self,
        params: SubscribeUpdatesParams,
    ) -> BoxStream<'a, Result<ModelUpdateEvent>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/subscribe/updates");
        request.query("modelKeys", &params.model_keys);
        crate::core::open_stream(self.transport, request)
    }
}

/// The ulp-users operations.
#[derive(Clone, Copy, Debug)]
pub struct UlpUsersApi<'a> {
    transport: &'a Transport,
}

impl<'a> UlpUsersApi<'a> {
    /// GET /v1/ulp-users
    pub async fn list(&self) -> Result<Vec<UlpUser>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/ulp-users");
        self.transport.fetch(request).await
    }

    /// GET /v1/ulp-users/{id}
    pub async fn get(&self, id: &str) -> Result<UlpUser> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/ulp-users/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }
}

/// The users operations.
#[derive(Clone, Copy, Debug)]
pub struct UsersApi<'a> {
    transport: &'a Transport,
}

impl<'a> UsersApi<'a> {
    /// GET /v1/users
    pub async fn list(&self) -> Result<Vec<User>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/users");
        self.transport.fetch(request).await
    }

    /// GET /v1/users/{id}
    pub async fn get(&self, id: &str) -> Result<User> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/users/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }
}

/// The viewers operations.
#[derive(Clone, Copy, Debug)]
pub struct ViewersApi<'a> {
    transport: &'a Transport,
}

impl<'a> ViewersApi<'a> {
    /// GET /v1/viewers
    pub async fn list(&self) -> Result<Vec<Viewer>> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/viewers");
        self.transport.fetch(request).await
    }

    /// GET /v1/viewers/{id}
    pub async fn get(&self, id: &str) -> Result<Viewer> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/viewers/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/viewers/{id}
    pub async fn patch(&self, id: &str, body: &ViewersPatchRequest) -> Result<Viewer> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/viewers/");
        request.segment(id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// Every documented Protect operation, grouped by resource.
#[derive(Clone, Debug)]
pub struct Protect {
    pub(crate) transport: Transport,
}

impl Protect {
    pub fn alarm_hubs(&self) -> AlarmHubsApi<'_> {
        AlarmHubsApi {
            transport: &self.transport,
        }
    }
    pub fn alarm_manager(&self) -> AlarmManagerApi<'_> {
        AlarmManagerApi {
            transport: &self.transport,
        }
    }
    pub fn arm_profiles(&self) -> ArmProfilesApi<'_> {
        ArmProfilesApi {
            transport: &self.transport,
        }
    }
    pub fn bridges(&self) -> BridgesApi<'_> {
        BridgesApi {
            transport: &self.transport,
        }
    }
    pub fn cameras(&self) -> CamerasApi<'_> {
        CamerasApi {
            transport: &self.transport,
        }
    }
    pub fn chimes(&self) -> ChimesApi<'_> {
        ChimesApi {
            transport: &self.transport,
        }
    }
    pub fn external_arm_profiles(&self) -> ExternalArmProfilesApi<'_> {
        ExternalArmProfilesApi {
            transport: &self.transport,
        }
    }
    pub fn files(&self) -> FilesApi<'_> {
        FilesApi {
            transport: &self.transport,
        }
    }
    pub fn fobs(&self) -> FobsApi<'_> {
        FobsApi {
            transport: &self.transport,
        }
    }
    pub fn lights(&self) -> LightsApi<'_> {
        LightsApi {
            transport: &self.transport,
        }
    }
    pub fn link_stations(&self) -> LinkStationsApi<'_> {
        LinkStationsApi {
            transport: &self.transport,
        }
    }
    pub fn liveviews(&self) -> LiveviewsApi<'_> {
        LiveviewsApi {
            transport: &self.transport,
        }
    }
    pub fn meta(&self) -> MetaApi<'_> {
        MetaApi {
            transport: &self.transport,
        }
    }
    pub fn nvrs(&self) -> NvrsApi<'_> {
        NvrsApi {
            transport: &self.transport,
        }
    }
    pub fn pos(&self) -> PosApi<'_> {
        PosApi {
            transport: &self.transport,
        }
    }
    pub fn relays(&self) -> RelaysApi<'_> {
        RelaysApi {
            transport: &self.transport,
        }
    }
    pub fn sensors(&self) -> SensorsApi<'_> {
        SensorsApi {
            transport: &self.transport,
        }
    }
    pub fn sirens(&self) -> SirensApi<'_> {
        SirensApi {
            transport: &self.transport,
        }
    }
    pub fn speakers(&self) -> SpeakersApi<'_> {
        SpeakersApi {
            transport: &self.transport,
        }
    }
    pub fn subscribe(&self) -> SubscribeApi<'_> {
        SubscribeApi {
            transport: &self.transport,
        }
    }
    pub fn ulp_users(&self) -> UlpUsersApi<'_> {
        UlpUsersApi {
            transport: &self.transport,
        }
    }
    pub fn users(&self) -> UsersApi<'_> {
        UsersApi {
            transport: &self.transport,
        }
    }
    pub fn viewers(&self) -> ViewersApi<'_> {
        ViewersApi {
            transport: &self.transport,
        }
    }
}
