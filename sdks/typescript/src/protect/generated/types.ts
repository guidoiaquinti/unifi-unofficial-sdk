// Code generated from the official UniFi Protect API v7.4.119. DO NOT EDIT.

import type { OpenString, UnknownVariant } from "../../core/index.js";

export const API_VERSION: string = "v7.4.119";

export interface AlarmHubBatteryConnectedEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  start: number;
  type: "alarmHubBatteryConnected";
}

export interface AlarmHubBatteryLowEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  start: number;
  type: "alarmHubBatteryLow";
}

export interface AlarmHubButtonPressEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata?: AlarmHubButtonPressEventMetadata;
  modelKey: "event";
  start: number;
  type: "alarmHubButtonPress";
}

export interface AlarmHubButtonPressEventMetadata {
  alarmType: AlarmHubButtonPressEventMetadataAlarmType;
  button: AlarmHubButtonPressEventMetadataButton;
  deviceId: AlarmHubButtonPressEventMetadataDeviceId;
  deviceName: AlarmHubButtonPressEventMetadataDeviceName;
  pin: AlarmHubButtonPressEventMetadataPin;
  status: AlarmHubButtonPressEventMetadataStatus;
}

export interface AlarmHubButtonPressEventMetadataAlarmType {
  text: AlarmHubButtonPressEventMetadataAlarmTypeText;
}

export type AlarmHubButtonPressEventMetadataAlarmTypeText = "smoke" | "CO" | "glassBreak" | "sensorButtonPress" | "tamper" | "short" | "cut" | OpenString;

export interface AlarmHubButtonPressEventMetadataButton {
  text: AlarmHubButtonPressEventMetadataButtonText;
}

export type AlarmHubButtonPressEventMetadataButtonText = "function" | "alarmHubButton" | "arm" | "disarm" | "night" | "panic" | "left" | "right" | "input1" | "input2" | "main" | OpenString;

export interface AlarmHubButtonPressEventMetadataDeviceId {
  text: string;
}

export interface AlarmHubButtonPressEventMetadataDeviceName {
  text: string;
}

export interface AlarmHubButtonPressEventMetadataPin {
  text: string;
}

export interface AlarmHubButtonPressEventMetadataStatus {
  text: string;
}

export interface AlarmHubDeviceTamperEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata?: AlarmHubDeviceTamperEventMetadata;
  modelKey: "event";
  start: number;
  type: "alarmHubDeviceTamper";
}

export interface AlarmHubDeviceTamperEventMetadata {
  deviceId: AlarmHubDeviceTamperEventMetadataDeviceId;
  deviceName?: AlarmHubDeviceTamperEventMetadataDeviceName;
  status: AlarmHubDeviceTamperEventMetadataStatus;
  userName?: string;
}

export interface AlarmHubDeviceTamperEventMetadataDeviceId {
  text: string;
}

export interface AlarmHubDeviceTamperEventMetadataDeviceName {
  text: string;
}

export interface AlarmHubDeviceTamperEventMetadataStatus {
  text: AlarmHubDeviceTamperEventMetadataStatusText;
}

export type AlarmHubDeviceTamperEventMetadataStatusText = "tampered" | "restored" | OpenString;

export interface AlarmHubEntryClosedEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata?: AlarmHubEntryClosedEventMetadata;
  modelKey: "event";
  start: number;
  type: "alarmHubEntryClosed";
}

export interface AlarmHubEntryClosedEventMetadata {
  deviceId: AlarmHubEntryClosedEventMetadataDeviceId;
  deviceName: AlarmHubEntryClosedEventMetadataDeviceName;
  pin: AlarmHubEntryClosedEventMetadataPin;
  status: AlarmHubEntryClosedEventMetadataStatus;
}

export interface AlarmHubEntryClosedEventMetadataDeviceId {
  text: string;
}

export interface AlarmHubEntryClosedEventMetadataDeviceName {
  text: string;
}

export interface AlarmHubEntryClosedEventMetadataPin {
  text: string;
}

export interface AlarmHubEntryClosedEventMetadataStatus {
  text: string;
}

export interface AlarmHubEntryOpenedEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata?: AlarmHubEntryOpenedEventMetadata;
  modelKey: "event";
  start: number;
  type: "alarmHubEntryOpened";
}

export interface AlarmHubEntryOpenedEventMetadata {
  deviceId: AlarmHubEntryOpenedEventMetadataDeviceId;
  deviceName: AlarmHubEntryOpenedEventMetadataDeviceName;
  pin: AlarmHubEntryOpenedEventMetadataPin;
  status: AlarmHubEntryOpenedEventMetadataStatus;
}

export interface AlarmHubEntryOpenedEventMetadataDeviceId {
  text: string;
}

export interface AlarmHubEntryOpenedEventMetadataDeviceName {
  text: string;
}

export interface AlarmHubEntryOpenedEventMetadataPin {
  text: string;
}

export interface AlarmHubEntryOpenedEventMetadataStatus {
  text: string;
}

export interface AlarmHubGlassBreakEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata?: AlarmHubGlassBreakEventMetadata;
  modelKey: "event";
  start: number;
  type: "alarmHubGlassBreak";
}

export interface AlarmHubGlassBreakEventMetadata {
  alarmType: AlarmHubGlassBreakEventMetadataAlarmType;
  deviceId: AlarmHubGlassBreakEventMetadataDeviceId;
  deviceName: AlarmHubGlassBreakEventMetadataDeviceName;
  pin: AlarmHubGlassBreakEventMetadataPin;
  status: AlarmHubGlassBreakEventMetadataStatus;
}

export interface AlarmHubGlassBreakEventMetadataAlarmType {
  text: AlarmHubGlassBreakEventMetadataAlarmTypeText;
}

export type AlarmHubGlassBreakEventMetadataAlarmTypeText = "smoke" | "CO" | "glassBreak" | "sensorButtonPress" | "tamper" | "short" | "cut" | OpenString;

export interface AlarmHubGlassBreakEventMetadataDeviceId {
  text: string;
}

export interface AlarmHubGlassBreakEventMetadataDeviceName {
  text: string;
}

export interface AlarmHubGlassBreakEventMetadataPin {
  text: string;
}

export interface AlarmHubGlassBreakEventMetadataStatus {
  text: string;
}

export interface AlarmHubMotionEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata?: AlarmHubMotionEventMetadata;
  modelKey: "event";
  start: number;
  type: "alarmHubMotion";
}

export interface AlarmHubMotionEventMetadata {
  deviceId: AlarmHubMotionEventMetadataDeviceId;
  deviceName: AlarmHubMotionEventMetadataDeviceName;
  pin: AlarmHubMotionEventMetadataPin;
  status: AlarmHubMotionEventMetadataStatus;
}

export interface AlarmHubMotionEventMetadataDeviceId {
  text: string;
}

export interface AlarmHubMotionEventMetadataDeviceName {
  text: string;
}

export interface AlarmHubMotionEventMetadataPin {
  text: string;
}

export interface AlarmHubMotionEventMetadataStatus {
  text: string;
}

export interface AlarmHubRelaySwitchedEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  start: number;
  type: "alarmHubRelaySwitched";
}

export interface AlarmHubSmokeEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata?: AlarmHubSmokeEventMetadata;
  modelKey: "event";
  start: number;
  type: "alarmHubSmoke";
}

export interface AlarmHubSmokeEventMetadata {
  alarmType: AlarmHubSmokeEventMetadataAlarmType;
  deviceId: AlarmHubSmokeEventMetadataDeviceId;
  deviceName: AlarmHubSmokeEventMetadataDeviceName;
  pin: AlarmHubSmokeEventMetadataPin;
  status: AlarmHubSmokeEventMetadataStatus;
}

export interface AlarmHubSmokeEventMetadataAlarmType {
  text: AlarmHubSmokeEventMetadataAlarmTypeText;
}

export type AlarmHubSmokeEventMetadataAlarmTypeText = "smoke" | "CO" | "glassBreak" | "sensorButtonPress" | "tamper" | "short" | "cut" | OpenString;

export interface AlarmHubSmokeEventMetadataDeviceId {
  text: string;
}

export interface AlarmHubSmokeEventMetadataDeviceName {
  text: string;
}

export interface AlarmHubSmokeEventMetadataPin {
  text: string;
}

export interface AlarmHubSmokeEventMetadataStatus {
  text: string;
}

export interface AlarmHubStatus {
  armed: AlarmHubStatusArmed;
  auxiliaryPowerTerminalStatus?: Record<string, AlarmHubStatusAuxiliaryPowerTerminalStatusValue>;
  battery?: AlarmHubStatusBattery;
  buckboost: AlarmHubStatusBuckboost;
  connector?: AlarmHubStatusConnector;
  cover?: AlarmHubStatusCover;
  currentMeterChannelStatus: Record<string, AlarmHubStatusCurrentMeterChannelStatusValue>;
  currentMeterStatus: Record<string, AlarmHubStatusCurrentMeterStatusValue>;
  deviceTamperStatus?: AlarmHubStatusDeviceTamperStatus;
  emergencyTerminalStatus?: AlarmHubStatusEmergencyTerminalStatus | null;
  input: Record<string, AlarmHubStatusInputValue>;
  inputPower?: AlarmHubStatusInputPower;
  inputTerminalStatus?: Record<string, AlarmHubStatusInputTerminalStatusValue>;
  output: Record<string, AlarmHubStatusOutputValue>;
  outputTerminalStatus?: Record<string, AlarmHubStatusOutputTerminalStatusValue>;
  poeout?: AlarmHubStatusPoeout;
  powerMeter: Record<string, AlarmHubStatusPowerMeterValue>;
}

export type AlarmHubStatusArmed = "on" | "off" | OpenString;

export interface AlarmHubStatusAuxiliaryPowerTerminalStatusValue {
  currentMa?: number;
  loadPercent?: number;
  minusPinStatus: AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus;
  plusPinStatus: AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus;
  status: AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatus;
}

export type AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus = "disabled" | "idle" | "not-connected" | "tamper" | "triggered" | "cut" | "short" | OpenString;

export type AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus = "disabled" | "idle" | "not-connected" | "tamper" | "triggered" | "cut" | "short" | OpenString;

export type AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatus = "not-connected" | "partially-connected" | "connected" | OpenString;

export interface AlarmHubStatusBattery {
  batteryStatus?: AlarmHubStatusBatteryBatteryStatus;
  charging?: AlarmHubStatusBatteryCharging;
  connection?: AlarmHubStatusBatteryConnection;
  voltage?: number;
}

export type AlarmHubStatusBatteryBatteryStatus = "ok" | "low" | "critical" | OpenString;

export type AlarmHubStatusBatteryCharging = "on" | "off" | OpenString;

export type AlarmHubStatusBatteryConnection = "connected" | "disconnected" | OpenString;

export type AlarmHubStatusBuckboost = "on" | "off" | OpenString;

export interface AlarmHubStatusConnector {
  "12v"?: Record<string, AlarmHubStatusConnectorN12VValue>;
  battery?: AlarmHubStatusConnectorBattery;
  emergency?: AlarmHubStatusConnectorEmergency;
  poeout?: AlarmHubStatusConnectorPoeout;
  relay?: Record<string, AlarmHubStatusConnectorRelayValue>;
  tb?: Record<string, AlarmHubStatusConnectorTbValue>;
}

export type AlarmHubStatusConnectorBattery = "connected" | "disconnected" | OpenString;

export interface AlarmHubStatusConnectorEmergency {
  "+": AlarmHubStatusConnectorEmergencyPlus;
  "-": AlarmHubStatusConnectorEmergencyMinus;
}

export type AlarmHubStatusConnectorEmergencyMinus = "connected" | "disconnected" | OpenString;

export type AlarmHubStatusConnectorEmergencyPlus = "connected" | "disconnected" | OpenString;

export interface AlarmHubStatusConnectorN12VValue {
  "+": AlarmHubStatusConnectorN12VValuePlus;
  "-": AlarmHubStatusConnectorN12VValueMinus;
}

export type AlarmHubStatusConnectorN12VValueMinus = "connected" | "disconnected" | OpenString;

export type AlarmHubStatusConnectorN12VValuePlus = "connected" | "disconnected" | OpenString;

export type AlarmHubStatusConnectorPoeout = "connected" | "disconnected" | OpenString;

export interface AlarmHubStatusConnectorRelayValue {
  com: AlarmHubStatusConnectorRelayValueCom;
  nc: AlarmHubStatusConnectorRelayValueNc;
  no: AlarmHubStatusConnectorRelayValueNo;
}

export type AlarmHubStatusConnectorRelayValueCom = "connected" | "disconnected" | OpenString;

export type AlarmHubStatusConnectorRelayValueNc = "connected" | "disconnected" | OpenString;

export type AlarmHubStatusConnectorRelayValueNo = "connected" | "disconnected" | OpenString;

export interface AlarmHubStatusConnectorTbValue {
  "+": AlarmHubStatusConnectorTbValuePlus;
  "-": AlarmHubStatusConnectorTbValueMinus;
}

export type AlarmHubStatusConnectorTbValueMinus = "connected" | "disconnected" | OpenString;

export type AlarmHubStatusConnectorTbValuePlus = "connected" | "disconnected" | OpenString;

export interface AlarmHubStatusCover {
  distance?: number;
  status?: AlarmHubStatusCoverStatus;
}

export type AlarmHubStatusCoverStatus = "open" | "close" | OpenString;

export interface AlarmHubStatusCurrentMeterChannelStatusValue {
  criticalAlarm: AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarm;
  criticalThreshold: number;
  value: number;
  warningAlarm: AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarm;
  warningThreshold: number;
}

export type AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarm = "normal" | "alert" | OpenString;

export type AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarm = "normal" | "alert" | OpenString;

export interface AlarmHubStatusCurrentMeterStatusValue {
  critical: AlarmHubStatusCurrentMeterStatusValueCritical;
  efuse: AlarmHubStatusCurrentMeterStatusValueEfuse;
  enable: AlarmHubStatusCurrentMeterStatusValueEnable;
  powerValid: AlarmHubStatusCurrentMeterStatusValuePowerValid;
  timingControl: AlarmHubStatusCurrentMeterStatusValueTimingControl;
  warning: AlarmHubStatusCurrentMeterStatusValueWarning;
}

export type AlarmHubStatusCurrentMeterStatusValueCritical = "normal" | "alert" | OpenString;

export type AlarmHubStatusCurrentMeterStatusValueEfuse = "normal" | "warning" | "fault" | OpenString;

export type AlarmHubStatusCurrentMeterStatusValueEnable = "on" | "off" | OpenString;

export type AlarmHubStatusCurrentMeterStatusValuePowerValid = "normal" | "alert" | OpenString;

export type AlarmHubStatusCurrentMeterStatusValueTimingControl = "normal" | "alert" | OpenString;

export type AlarmHubStatusCurrentMeterStatusValueWarning = "normal" | "alert" | OpenString;

export type AlarmHubStatusDeviceTamperStatus = "tampered" | "restored" | OpenString;

export interface AlarmHubStatusEmergencyTerminalStatus {
  idleSubState?: AlarmHubStatusEmergencyTerminalStatusIdleSubState;
  minusPinStatus: AlarmHubStatusEmergencyTerminalStatusMinusPinStatus;
  plusPinStatus: AlarmHubStatusEmergencyTerminalStatusPlusPinStatus;
  terminalStatus: AlarmHubStatusEmergencyTerminalStatusTerminalStatus;
}

export type AlarmHubStatusEmergencyTerminalStatusIdleSubState = "open" | "closed" | OpenString;

export type AlarmHubStatusEmergencyTerminalStatusMinusPinStatus = "disabled" | "idle" | "not-connected" | "tamper" | "triggered" | "cut" | "short" | OpenString;

export type AlarmHubStatusEmergencyTerminalStatusPlusPinStatus = "disabled" | "idle" | "not-connected" | "tamper" | "triggered" | "cut" | "short" | OpenString;

export type AlarmHubStatusEmergencyTerminalStatusTerminalStatus = "disabled" | "idle" | "not-connected" | "tamper" | "triggered" | "cut" | "short" | "partially-connected" | OpenString;

export interface AlarmHubStatusInputPower {
  bt?: AlarmHubStatusInputPowerBt;
  typ1?: AlarmHubStatusInputPowerTyp1;
  typ2?: AlarmHubStatusInputPowerTyp2;
}

export type AlarmHubStatusInputPowerBt = "low" | "high" | OpenString;

export type AlarmHubStatusInputPowerTyp1 = "low" | "high" | OpenString;

export type AlarmHubStatusInputPowerTyp2 = "low" | "high" | OpenString;

export interface AlarmHubStatusInputTerminalStatusValue {
  idleSubState?: AlarmHubStatusInputTerminalStatusValueIdleSubState;
  minusPinStatus: AlarmHubStatusInputTerminalStatusValueMinusPinStatus;
  plusPinStatus: AlarmHubStatusInputTerminalStatusValuePlusPinStatus;
  terminalStatus: AlarmHubStatusInputTerminalStatusValueTerminalStatus;
}

export type AlarmHubStatusInputTerminalStatusValueIdleSubState = "open" | "closed" | OpenString;

export type AlarmHubStatusInputTerminalStatusValueMinusPinStatus = "disabled" | "idle" | "not-connected" | "tamper" | "triggered" | "cut" | "short" | OpenString;

export type AlarmHubStatusInputTerminalStatusValuePlusPinStatus = "disabled" | "idle" | "not-connected" | "tamper" | "triggered" | "cut" | "short" | OpenString;

export type AlarmHubStatusInputTerminalStatusValueTerminalStatus = "disabled" | "idle" | "not-connected" | "tamper" | "triggered" | "cut" | "short" | "partially-connected" | OpenString;

export interface AlarmHubStatusInputValue {
  allowedArmingProfiles?: Array<string>;
  cameraId?: string | null;
  enable: AlarmHubStatusInputValueEnable;
  eolr: number;
  inputType?: AlarmHubStatusInputValueInputType;
  lastTriggeredAt?: number | null;
  name?: string;
  powerReset?: boolean;
  resistor: number;
  status: AlarmHubStatusInputValueStatus;
  trigger: number;
  triggerOnCurrentArmingProfile?: AlarmHubStatusInputValueTriggerOnCurrentArmingProfile;
  triggerWhenDisarmed?: AlarmHubStatusInputValueTriggerWhenDisarmed;
  type: string;
}

export type AlarmHubStatusInputValueEnable = "on" | "off" | OpenString;

export type AlarmHubStatusInputValueInputType = "MOTION" | "ENTRY" | "SMOKE" | "GLASS_BREAK" | "EMERGENCY_BUTTON" | OpenString;

export type AlarmHubStatusInputValueStatus = "normal" | "alarm" | "fault" | "short" | "cut" | OpenString;

export type AlarmHubStatusInputValueTriggerOnCurrentArmingProfile = "on" | "off" | OpenString;

export type AlarmHubStatusInputValueTriggerWhenDisarmed = "on" | "off" | OpenString;

export interface AlarmHubStatusOutputTerminalStatusValue {
  efuseAlert: AlarmHubStatusOutputTerminalStatusValueEfuseAlert;
  mode: AlarmHubStatusOutputTerminalStatusValueMode;
  pins: AlarmHubStatusOutputTerminalStatusValuePins;
  statusLabel: AlarmHubStatusOutputTerminalStatusValueStatusLabel;
  wiredPins: Array<AlarmHubStatusOutputTerminalStatusValueWiredPin>;
}

export type AlarmHubStatusOutputTerminalStatusValueEfuseAlert = "none" | "high-current" | "over-current" | OpenString;

export type AlarmHubStatusOutputTerminalStatusValueMode = "dry-contact" | "powered-12v" | OpenString;

export interface AlarmHubStatusOutputTerminalStatusValuePins {
  com: AlarmHubStatusOutputTerminalStatusValuePinsCom;
  nc: AlarmHubStatusOutputTerminalStatusValuePinsNc;
  no: AlarmHubStatusOutputTerminalStatusValuePinsNo;
}

export type AlarmHubStatusOutputTerminalStatusValuePinsCom = "disabled" | "idle" | "not-connected" | "tamper" | "triggered" | "cut" | "short" | OpenString;

export type AlarmHubStatusOutputTerminalStatusValuePinsNc = "disabled" | "idle" | "not-connected" | "tamper" | "triggered" | "cut" | "short" | OpenString;

export type AlarmHubStatusOutputTerminalStatusValuePinsNo = "disabled" | "idle" | "not-connected" | "tamper" | "triggered" | "cut" | "short" | OpenString;

export type AlarmHubStatusOutputTerminalStatusValueStatusLabel = "disabled" | "off" | "active" | OpenString;

export type AlarmHubStatusOutputTerminalStatusValueWiredPin = "+" | "-" | "nc" | "no" | "com" | OpenString;

export interface AlarmHubStatusOutputValue {
  active: AlarmHubStatusOutputValueActive;
  delay?: number;
  duration?: number;
  enable: AlarmHubStatusOutputValueEnable;
  name?: string;
  status: AlarmHubStatusOutputValueStatus;
}

export type AlarmHubStatusOutputValueActive = "on" | "off" | OpenString;

export type AlarmHubStatusOutputValueEnable = "on" | "off" | OpenString;

export type AlarmHubStatusOutputValueStatus = "wet" | "dry" | OpenString;

export interface AlarmHubStatusPoeout {
  connection?: AlarmHubStatusPoeoutConnection;
  powerSupply?: AlarmHubStatusPoeoutPowerSupply;
}

export type AlarmHubStatusPoeoutConnection = "connected" | "disconnected" | OpenString;

export type AlarmHubStatusPoeoutPowerSupply = "on" | "off" | OpenString;

export interface AlarmHubStatusPowerMeterValue {
  alarm: AlarmHubStatusPowerMeterValueAlarm;
  current: number;
  efuse: AlarmHubStatusPowerMeterValueEfuse;
  enable: AlarmHubStatusPowerMeterValueEnable;
  power: number;
  powerThreshold: number;
  voltage: number;
}

export type AlarmHubStatusPowerMeterValueAlarm = "normal" | "alert" | OpenString;

export type AlarmHubStatusPowerMeterValueEfuse = "normal" | "warning" | "fault" | OpenString;

export type AlarmHubStatusPowerMeterValueEnable = "on" | "off" | OpenString;

export interface AlarmHubTamperEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata?: AlarmHubTamperEventMetadata;
  modelKey: "event";
  start: number;
  type: "alarmHubTamper";
}

export interface AlarmHubTamperEventMetadata {
  alarmType: AlarmHubTamperEventMetadataAlarmType;
  deviceId: AlarmHubTamperEventMetadataDeviceId;
  deviceName: AlarmHubTamperEventMetadataDeviceName;
  pin: AlarmHubTamperEventMetadataPin;
  status: AlarmHubTamperEventMetadataStatus;
}

export interface AlarmHubTamperEventMetadataAlarmType {
  text: AlarmHubTamperEventMetadataAlarmTypeText;
}

export type AlarmHubTamperEventMetadataAlarmTypeText = "smoke" | "CO" | "glassBreak" | "sensorButtonPress" | "tamper" | "short" | "cut" | OpenString;

export interface AlarmHubTamperEventMetadataDeviceId {
  text: string;
}

export interface AlarmHubTamperEventMetadataDeviceName {
  text: string;
}

export interface AlarmHubTamperEventMetadataPin {
  text: string;
}

export interface AlarmHubTamperEventMetadataStatus {
  text: string;
}

export interface AlarmHubsPatchRequest {
  name?: string;
}

export interface AlarmHubsTriggerOutputRequest {
  delay?: number;
  duration?: number;
  enable?: boolean;
}

export interface AlarmSettings {
  isEnabled?: boolean;
}

export interface ArmProfile {
  activationDelay: number;
  automations: Array<string>;
  createdAt: number;
  creator: string | null;
  id: string;
  name: string;
  recordEverything: boolean;
  schedules: Array<ArmSchedule>;
  updatedAt: number;
}

export interface ArmProfilesCreateRequest {
  activationDelay: number;
  automations: Array<string>;
  name: string;
  recordEverything: boolean;
  schedules: Array<ArmSchedule>;
}

export interface ArmProfilesPatchRequest {
  activationDelay?: number;
  automations?: Array<string>;
  name?: string;
  recordEverything?: boolean;
  schedules?: Array<ArmSchedule>;
}

export interface ArmProfilesPatchSettingsRequest {
  armProfileId: string;
}

export interface ArmSchedule {
  end: string;
  start: string;
}

export type AssetFileType = "animations" | OpenString;

export type AudioType = "alrmSmoke" | "alrmCmonx" | "alrmSiren" | "alrmBabyCry" | "alrmSpeak" | "alrmBark" | "alrmBurglar" | "alrmCarHorn" | "alrmGlassBreak" | OpenString;

export interface BatteryStatus {
  isLow?: boolean;
  percentage?: number | null;
}

export interface Bridge {
  clients: Array<string>;
  guid: string | null;
  id: string;
  mac: string;
  maxClients: number;
  modelKey: "bridge";
  name: string | null;
  platform: string | null;
  state: DeviceState;
  type: string | null;
}

export interface BridgesPatchRequest {
  name?: string;
}

export interface Camera {
  activePatrolSlot: number | null;
  featureFlags: CameraFeatureFlags;
  guid: string | null;
  hasPackageCamera: boolean;
  hdrType: HdrType;
  id: string;
  isMicEnabled: boolean;
  lcdMessage: LcdMessageUnion;
  ledSettings: LedSettings;
  mac: string;
  micVolume: number;
  modelKey: "camera";
  name: string | null;
  osdSettings: OsdSettings;
  smartDetectSettings: SmartDetectSettings;
  state: DeviceState;
  type: string | null;
  videoMode: VideoMode;
}

export interface CameraDigitalInputChangedEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata: CameraDigitalInputChangedEventMetadata;
  modelKey: "event";
  start: number;
  type: "cameraDigitalInputChanged";
}

export interface CameraDigitalInputChangedEventMetadata {
  inputChannel?: CameraDigitalInputChangedEventMetadataInputChannel;
  inputState: CameraDigitalInputChangedEventMetadataInputState;
  inputToken?: CameraDigitalInputChangedEventMetadataInputToken;
}

export interface CameraDigitalInputChangedEventMetadataInputChannel {
  text: string;
}

export interface CameraDigitalInputChangedEventMetadataInputState {
  text: CameraDigitalInputChangedEventMetadataInputStateText;
}

export type CameraDigitalInputChangedEventMetadataInputStateText = "circuitClosed" | "circuitOpen" | OpenString;

export interface CameraDigitalInputChangedEventMetadataInputToken {
  text: string;
}

export interface CameraFeatureFlags {
  hasHdr: boolean;
  hasLedStatus: boolean;
  hasMic: boolean;
  hasSpeaker: boolean;
  smartDetectAudioTypes: Array<CameraFeatureFlagsSmartDetectAudioType>;
  smartDetectTypes: Array<CameraFeatureFlagsSmartDetectType>;
  supportFullHdSnapshot: boolean;
  videoModes: Array<CameraFeatureFlagsVideoMode>;
}

export type CameraFeatureFlagsSmartDetectAudioType = "alrmSmoke" | "alrmCmonx" | "alrmSiren" | "alrmBabyCry" | "alrmSpeak" | "alrmBark" | "alrmBurglar" | "alrmCarHorn" | "alrmGlassBreak" | OpenString;

export type CameraFeatureFlagsSmartDetectType = "person" | "vehicle" | "package" | "licensePlate" | "face" | "animal" | OpenString;

export type CameraFeatureFlagsVideoMode = "default" | "highFps" | "homekit" | "sport" | "slowShutter" | "lprReflex" | "lprNoneReflex" | "antiFlicker" | OpenString;

export interface CameraMotionEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  start: number;
  type: "motion";
}

export interface CameraSmartDetectAudioEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  smartDetectTypes: Array<CameraSmartDetectAudioEventSmartDetectType> | null;
  start: number;
  type: "smartAudioDetect";
}

export type CameraSmartDetectAudioEventSmartDetectType = "alrmSmoke" | "alrmCmonx" | "alrmSiren" | "alrmBabyCry" | "alrmSpeak" | "alrmBark" | "alrmBurglar" | "alrmCarHorn" | "alrmGlassBreak" | OpenString;

export interface CameraSmartDetectLineEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  smartDetectTypes: Array<CameraSmartDetectLineEventSmartDetectType> | null;
  start: number;
  type: "smartDetectLine";
}

export type CameraSmartDetectLineEventSmartDetectType = "person" | "vehicle" | "package" | "licensePlate" | "face" | "animal" | OpenString;

export interface CameraSmartDetectLoiterEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  smartDetectTypes: Array<CameraSmartDetectLoiterEventSmartDetectType> | null;
  start: number;
  type: "smartDetectLoiterZone";
}

export type CameraSmartDetectLoiterEventSmartDetectType = "person" | "vehicle" | "package" | "licensePlate" | "face" | "animal" | OpenString;

export interface CameraSmartDetectZoneEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  smartDetectTypes: Array<CameraSmartDetectZoneEventSmartDetectType> | null;
  start: number;
  type: "smartDetectZone";
}

export type CameraSmartDetectZoneEventSmartDetectType = "person" | "vehicle" | "package" | "licensePlate" | "face" | "animal" | OpenString;

export interface CamerasCreateRtspsStreamRequest {
  qualities: Array<ChannelQuality>;
}

export interface CamerasPatchRequest {
  hdrType?: HdrType;
  lcdMessage?: LcdMessage;
  ledSettings?: CamerasPatchRequestLedSettings;
  micVolume?: number;
  name?: string;
  osdSettings?: CamerasPatchRequestOsdSettings;
  smartDetectSettings?: CamerasPatchRequestSmartDetectSettings;
  videoMode?: VideoMode;
}

export interface CamerasPatchRequestLedSettings {
  floodLed?: boolean;
  isEnabled?: boolean;
  welcomeLed?: boolean;
}

export interface CamerasPatchRequestOsdSettings {
  isDateEnabled?: boolean;
  isDebugEnabled?: boolean;
  isLogoEnabled?: boolean;
  isNameEnabled?: boolean;
  overlayLocation?: OsdOverlayLocation;
}

export interface CamerasPatchRequestSmartDetectSettings {
  audioTypes?: Array<AudioType>;
  objectTypes?: Array<ObjectType>;
}

export type ChannelQuality = "high" | "medium" | "low" | "package" | OpenString;

export interface Chime {
  cameraIds: Array<string>;
  guid: string | null;
  id: string;
  mac: string;
  modelKey: "chime";
  name: string | null;
  ringSettings: Array<RingSettings>;
  state: DeviceState;
  type: string | null;
}

export interface ChimesPatchRequest {
  cameraIds?: Array<string>;
  name?: string;
  ringSettings?: Array<RingSettings>;
}

export interface CreatedRtspsStreams {
  high?: string;
  low?: string;
  medium?: string;
  package?: string;
}

export interface DeviceEvent {
  item: unknown;
  type: string;
}

export type DeviceState = "CONNECTED" | "CONNECTING" | "DISCONNECTED" | OpenString;

export interface DoorbellSettings {
  customImages?: Array<DoorbellSettingsCustomImage>;
  customMessages?: Array<string>;
  defaultMessageResetTimeoutMs?: number;
  defaultMessageText?: string;
}

export interface DoorbellSettingsCustomImage {
  preview: string;
  sprite: string;
}

export type Event = AlarmHubBatteryConnectedEvent | AlarmHubBatteryLowEvent | AlarmHubButtonPressEvent | AlarmHubDeviceTamperEvent | AlarmHubEntryClosedEvent | AlarmHubEntryOpenedEvent | AlarmHubGlassBreakEvent | AlarmHubMotionEvent | AlarmHubRelaySwitchedEvent | AlarmHubSmokeEvent | AlarmHubTamperEvent | CameraDigitalInputChangedEvent | CameraMotionEvent | CameraSmartDetectAudioEvent | CameraSmartDetectLineEvent | CameraSmartDetectLoiterEvent | CameraSmartDetectZoneEvent | FingerprintIdentifiedEvent | LightMotionEvent | NfcCardScannedEvent | RelayInputChangedEvent | RingEvent | SensorAlarmEvent | SensorBatteryLowEvent | SensorButtonPressedEvent | SensorClosedEvent | SensorCoFaultEvent | SensorExtremeValueEvent | SensorMotionEvent | SensorOpenEvent | SensorSmokeBatteryLowEvent | SensorSmokeEndOfLifeEvent | SensorSmokeFaultEvent | SensorSmokeNeedsCleaningEvent | SensorSmokeTestEvent | SensorTamperEvent | SensorVapeEvent | SensorWaterLeakEvent | UnknownVariant;
export function isEventAlarmHubBatteryConnectedEvent(value: Event): value is AlarmHubBatteryConnectedEvent {
  return (value as { [key: string]: unknown })["type"] === "alarmHubBatteryConnected";
}
export function isEventAlarmHubBatteryLowEvent(value: Event): value is AlarmHubBatteryLowEvent {
  return (value as { [key: string]: unknown })["type"] === "alarmHubBatteryLow";
}
export function isEventAlarmHubButtonPressEvent(value: Event): value is AlarmHubButtonPressEvent {
  return (value as { [key: string]: unknown })["type"] === "alarmHubButtonPress";
}
export function isEventAlarmHubDeviceTamperEvent(value: Event): value is AlarmHubDeviceTamperEvent {
  return (value as { [key: string]: unknown })["type"] === "alarmHubDeviceTamper";
}
export function isEventAlarmHubEntryClosedEvent(value: Event): value is AlarmHubEntryClosedEvent {
  return (value as { [key: string]: unknown })["type"] === "alarmHubEntryClosed";
}
export function isEventAlarmHubEntryOpenedEvent(value: Event): value is AlarmHubEntryOpenedEvent {
  return (value as { [key: string]: unknown })["type"] === "alarmHubEntryOpened";
}
export function isEventAlarmHubGlassBreakEvent(value: Event): value is AlarmHubGlassBreakEvent {
  return (value as { [key: string]: unknown })["type"] === "alarmHubGlassBreak";
}
export function isEventAlarmHubMotionEvent(value: Event): value is AlarmHubMotionEvent {
  return (value as { [key: string]: unknown })["type"] === "alarmHubMotion";
}
export function isEventAlarmHubRelaySwitchedEvent(value: Event): value is AlarmHubRelaySwitchedEvent {
  return (value as { [key: string]: unknown })["type"] === "alarmHubRelaySwitched";
}
export function isEventAlarmHubSmokeEvent(value: Event): value is AlarmHubSmokeEvent {
  return (value as { [key: string]: unknown })["type"] === "alarmHubSmoke";
}
export function isEventAlarmHubTamperEvent(value: Event): value is AlarmHubTamperEvent {
  return (value as { [key: string]: unknown })["type"] === "alarmHubTamper";
}
export function isEventCameraDigitalInputChangedEvent(value: Event): value is CameraDigitalInputChangedEvent {
  return (value as { [key: string]: unknown })["type"] === "cameraDigitalInputChanged";
}
export function isEventCameraMotionEvent(value: Event): value is CameraMotionEvent {
  return (value as { [key: string]: unknown })["type"] === "motion";
}
export function isEventCameraSmartDetectAudioEvent(value: Event): value is CameraSmartDetectAudioEvent {
  return (value as { [key: string]: unknown })["type"] === "smartAudioDetect";
}
export function isEventCameraSmartDetectLineEvent(value: Event): value is CameraSmartDetectLineEvent {
  return (value as { [key: string]: unknown })["type"] === "smartDetectLine";
}
export function isEventCameraSmartDetectLoiterEvent(value: Event): value is CameraSmartDetectLoiterEvent {
  return (value as { [key: string]: unknown })["type"] === "smartDetectLoiterZone";
}
export function isEventCameraSmartDetectZoneEvent(value: Event): value is CameraSmartDetectZoneEvent {
  return (value as { [key: string]: unknown })["type"] === "smartDetectZone";
}
export function isEventFingerprintIdentifiedEvent(value: Event): value is FingerprintIdentifiedEvent {
  return (value as { [key: string]: unknown })["type"] === "fingerprintIdentified";
}
export function isEventLightMotionEvent(value: Event): value is LightMotionEvent {
  return (value as { [key: string]: unknown })["type"] === "lightMotion";
}
export function isEventNfcCardScannedEvent(value: Event): value is NfcCardScannedEvent {
  return (value as { [key: string]: unknown })["type"] === "nfcCardScanned";
}
export function isEventRelayInputChangedEvent(value: Event): value is RelayInputChangedEvent {
  return (value as { [key: string]: unknown })["type"] === "relayInputChanged";
}
export function isEventRingEvent(value: Event): value is RingEvent {
  return (value as { [key: string]: unknown })["type"] === "ring";
}
export function isEventSensorAlarmEvent(value: Event): value is SensorAlarmEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorAlarm";
}
export function isEventSensorBatteryLowEvent(value: Event): value is SensorBatteryLowEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorBatteryLow";
}
export function isEventSensorButtonPressedEvent(value: Event): value is SensorButtonPressedEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorButtonPressed";
}
export function isEventSensorClosedEvent(value: Event): value is SensorClosedEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorClosed";
}
export function isEventSensorCoFaultEvent(value: Event): value is SensorCoFaultEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorCoFault";
}
export function isEventSensorExtremeValueEvent(value: Event): value is SensorExtremeValueEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorExtremeValues";
}
export function isEventSensorMotionEvent(value: Event): value is SensorMotionEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorMotion";
}
export function isEventSensorOpenEvent(value: Event): value is SensorOpenEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorOpened";
}
export function isEventSensorSmokeBatteryLowEvent(value: Event): value is SensorSmokeBatteryLowEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorSmokeBatteryLow";
}
export function isEventSensorSmokeEndOfLifeEvent(value: Event): value is SensorSmokeEndOfLifeEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorSmokeEndOfLife";
}
export function isEventSensorSmokeFaultEvent(value: Event): value is SensorSmokeFaultEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorSmokeFault";
}
export function isEventSensorSmokeNeedsCleaningEvent(value: Event): value is SensorSmokeNeedsCleaningEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorSmokeNeedsCleaning";
}
export function isEventSensorSmokeTestEvent(value: Event): value is SensorSmokeTestEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorSmokeTest";
}
export function isEventSensorTamperEvent(value: Event): value is SensorTamperEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorTamper";
}
export function isEventSensorVapeEvent(value: Event): value is SensorVapeEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorVape";
}
export function isEventSensorWaterLeakEvent(value: Event): value is SensorWaterLeakEvent {
  return (value as { [key: string]: unknown })["type"] === "sensorWaterLeak";
}

export interface EventAdd {
  item: Event;
  type: "add";
}

export interface EventUpdate {
  item: Event;
  type: "update";
}

export interface ExistingRtspsStreams {
  high?: string | null;
  low?: string | null;
  medium?: string | null;
  package?: string | null;
}

export interface ExternalArmProfile {
  activation_delay?: number;
  active_breach_id?: number;
  alarm_ids: Array<string>;
  arms_without_pin?: boolean;
  created_at: string;
  created_by?: string;
  deactivation_delay?: number;
  has_pin?: boolean;
  id: string;
  schedule?: ExternalArmProfileSchedule;
  skips_pin_lockout?: boolean;
  state: ExternalArmProfileState;
  state_promotion_due_at?: string;
  state_set_at?: string;
  title: string;
  updated_at?: string;
  updated_by?: string;
}

export type ExternalArmProfileDay = ExternalArmProfileDayAllDay | ExternalArmProfileDayIntervals | UnknownVariant;
export function isExternalArmProfileDayExternalArmProfileDayAllDay(value: ExternalArmProfileDay): value is ExternalArmProfileDayAllDay {
  return (value as { [key: string]: unknown })["type"] === "all_day";
}
export function isExternalArmProfileDayExternalArmProfileDayIntervals(value: ExternalArmProfileDay): value is ExternalArmProfileDayIntervals {
  return (value as { [key: string]: unknown })["type"] === "intervals";
}

export interface ExternalArmProfileDayAllDay {
  type: "all_day";
}

export interface ExternalArmProfileDayIntervals {
  entries: Array<ExternalArmProfileDayIntervalsEntry>;
  type: "intervals";
}

export interface ExternalArmProfileDayIntervalsEntry {
  end: ExternalArmProfileDayIntervalsEntryEnd;
  start: ExternalArmProfileDayIntervalsEntryStart;
}

export interface ExternalArmProfileDayIntervalsEntryEnd {
  hour: number;
  minute: number;
}

export interface ExternalArmProfileDayIntervalsEntryStart {
  hour: number;
  minute: number;
}

export type ExternalArmProfileDayPatch = ExternalArmProfileDayPatchAllDay | ExternalArmProfileDayPatchIntervals | UnknownVariant;
export function isExternalArmProfileDayPatchExternalArmProfileDayPatchAllDay(value: ExternalArmProfileDayPatch): value is ExternalArmProfileDayPatchAllDay {
  return (value as { [key: string]: unknown })["type"] === "all_day";
}
export function isExternalArmProfileDayPatchExternalArmProfileDayPatchIntervals(value: ExternalArmProfileDayPatch): value is ExternalArmProfileDayPatchIntervals {
  return (value as { [key: string]: unknown })["type"] === "intervals";
}

export interface ExternalArmProfileDayPatchAllDay {
  type: "all_day";
}

export interface ExternalArmProfileDayPatchIntervals {
  entries: Array<ExternalArmProfileDayPatchIntervalsEntry>;
  type: "intervals";
}

export interface ExternalArmProfileDayPatchIntervalsEntry {
  end: ExternalArmProfileDayPatchIntervalsEntryEnd;
  start: ExternalArmProfileDayPatchIntervalsEntryStart;
}

export interface ExternalArmProfileDayPatchIntervalsEntryEnd {
  hour: number;
  minute: number;
}

export interface ExternalArmProfileDayPatchIntervalsEntryStart {
  hour: number;
  minute: number;
}

export type ExternalArmProfileDayRequest = ExternalArmProfileDayRequestAllDay | ExternalArmProfileDayRequestIntervals | UnknownVariant;
export function isExternalArmProfileDayRequestExternalArmProfileDayRequestAllDay(value: ExternalArmProfileDayRequest): value is ExternalArmProfileDayRequestAllDay {
  return (value as { [key: string]: unknown })["type"] === "all_day";
}
export function isExternalArmProfileDayRequestExternalArmProfileDayRequestIntervals(value: ExternalArmProfileDayRequest): value is ExternalArmProfileDayRequestIntervals {
  return (value as { [key: string]: unknown })["type"] === "intervals";
}

export interface ExternalArmProfileDayRequestAllDay {
  type: "all_day";
}

export interface ExternalArmProfileDayRequestIntervals {
  entries: Array<ExternalArmProfileDayRequestIntervalsEntry>;
  type: "intervals";
}

export interface ExternalArmProfileDayRequestIntervalsEntry {
  end: ExternalArmProfileDayRequestIntervalsEntryEnd;
  start: ExternalArmProfileDayRequestIntervalsEntryStart;
}

export interface ExternalArmProfileDayRequestIntervalsEntryEnd {
  hour: number;
  minute: number;
}

export interface ExternalArmProfileDayRequestIntervalsEntryStart {
  hour: number;
  minute: number;
}

export interface ExternalArmProfilePatch {
  activation_delay?: number | null;
  alarm_ids?: Array<string> | null;
  deactivation_delay?: number | null;
  pin_code?: string | null;
  pin_codes?: Array<ExternalArmProfilePatchPinCode> | null;
  schedule?: ExternalArmProfilePatchSchedule | null;
  title?: string;
}

export interface ExternalArmProfilePatchPinCode {
  code: string;
  title: string;
}

export interface ExternalArmProfilePatchSchedule {
  fri?: ExternalArmProfileDayPatch;
  mon?: ExternalArmProfileDayPatch;
  sat?: ExternalArmProfileDayPatch;
  sun?: ExternalArmProfileDayPatch;
  thu?: ExternalArmProfileDayPatch;
  tue?: ExternalArmProfileDayPatch;
  wed?: ExternalArmProfileDayPatch;
}

export interface ExternalArmProfileRequest {
  activation_delay?: number;
  alarm_ids?: Array<string>;
  deactivation_delay?: number;
  pin_code?: string | null;
  pin_codes?: Array<ExternalArmProfileRequestPinCode> | null;
  schedule?: ExternalArmProfileRequestSchedule;
  title: string;
}

export interface ExternalArmProfileRequestPinCode {
  code: string;
  title: string;
}

export interface ExternalArmProfileRequestSchedule {
  fri?: ExternalArmProfileDayRequest;
  mon?: ExternalArmProfileDayRequest;
  sat?: ExternalArmProfileDayRequest;
  sun?: ExternalArmProfileDayRequest;
  thu?: ExternalArmProfileDayRequest;
  tue?: ExternalArmProfileDayRequest;
  wed?: ExternalArmProfileDayRequest;
}

export interface ExternalArmProfileSchedule {
  fri?: ExternalArmProfileDay;
  mon?: ExternalArmProfileDay;
  sat?: ExternalArmProfileDay;
  sun?: ExternalArmProfileDay;
  thu?: ExternalArmProfileDay;
  tue?: ExternalArmProfileDay;
  wed?: ExternalArmProfileDay;
}

export type ExternalArmProfileState = "breached" | "breaching" | "armed" | "disarmed" | "arming" | OpenString;

export interface FileSchema {
  name: string;
  originalName?: string;
  path: string;
  type: AssetFileType;
}

export interface FingerprintIdentifiedEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata: FingerprintMetadata;
  modelKey: "event";
  start: number;
  type: "fingerprintIdentified";
}

export interface FingerprintMetadata {
  fingerprint: FingerprintMetadataFingerprint;
}

export interface FingerprintMetadataFingerprint {
  ulpId: string | null;
}

export interface Fob {
  armControlSettings: FobArmControlSettings;
  awayState: FobAwayState;
  buttonLabels: FobButtonLabels;
  featureFlags: FobFeatureFlags;
  guid: string | null;
  id: string;
  keypadSettings: FobKeypadSettings;
  mac: string;
  modelKey: "fob";
  name: string | null;
  state: DeviceState;
  type: string | null;
  wirelessConnectionState: WirelessConnectionState;
}

export interface FobArmControlSettings {
  armProfileId: string | null;
  enabled: boolean;
  nightProfileId: string | null;
}

export type FobAwayState = "ONLINE" | "RECENTLY_SEEN" | "NO_RECENT_HEARTBEAT" | "DEVICE_LOST" | OpenString;

export type FobButton = "function" | "alarmHubButton" | "arm" | "disarm" | "night" | "panic" | "left" | "right" | "input1" | "input2" | "main" | OpenString;

export type FobButtonLabels = "securityActions" | "positionHint" | OpenString;

export interface FobFeatureFlags {
  buttons: Array<FobButton>;
  hasKeypad: boolean;
}

export interface FobKeypadSettings {
  armIndicatorBrightness: number;
  armIndicatorEnabled: boolean;
  armIndicatorInterval: number;
  beepEnabled: boolean;
  beepVolume: number;
  nightIndicatorBrightness: number;
  nightIndicatorEnabled: boolean;
  nightIndicatorInterval: number;
}

export interface FobsPatchRequest {
  name?: string;
}

export type ForceHighQuality = "true" | "false" | OpenString;

export interface GetMetaInfoResponse {
  applicationVersion: string;
}

export type GetSubscribeEventsResponse = EventAdd | EventUpdate | UnknownVariant;
export function isGetSubscribeEventsResponseEventAdd(value: GetSubscribeEventsResponse): value is EventAdd {
  return (value as { [key: string]: unknown })["type"] === "add";
}
export function isGetSubscribeEventsResponseEventUpdate(value: GetSubscribeEventsResponse): value is EventUpdate {
  return (value as { [key: string]: unknown })["type"] === "update";
}

export interface GlassBreakSettings {
  isEnabled?: boolean;
  sensitivity?: number;
  sensitivityWhenArmed?: number;
}

export type HdrType = "auto" | "on" | "off" | OpenString;

export interface HumiditySettings {
  highThreshold?: number | null;
  isEnabled?: boolean;
  lowThreshold?: number | null;
  margin?: number;
}

export type LcdMessage = LcdMessageCustomMessage | LcdMessageDoNotDisturb | LcdMessageImage | LcdMessageLeavePackageAtDoor | UnknownVariant;
export function isLcdMessageLcdMessageCustomMessage(value: LcdMessage): value is LcdMessageCustomMessage {
  return (value as { [key: string]: unknown })["type"] === "CUSTOM_MESSAGE";
}
export function isLcdMessageLcdMessageDoNotDisturb(value: LcdMessage): value is LcdMessageDoNotDisturb {
  return (value as { [key: string]: unknown })["type"] === "DO_NOT_DISTURB";
}
export function isLcdMessageLcdMessageImage(value: LcdMessage): value is LcdMessageImage {
  return (value as { [key: string]: unknown })["type"] === "IMAGE";
}
export function isLcdMessageLcdMessageLeavePackageAtDoor(value: LcdMessage): value is LcdMessageLeavePackageAtDoor {
  return (value as { [key: string]: unknown })["type"] === "LEAVE_PACKAGE_AT_DOOR";
}

export interface LcdMessageCustomMessage {
  resetAt?: number | null;
  text: string;
  type: "CUSTOM_MESSAGE";
}

export interface LcdMessageDoNotDisturb {
  resetAt?: number | null;
  type: "DO_NOT_DISTURB";
}

export interface LcdMessageImage {
  resetAt?: number | null;
  text: string;
  type: "IMAGE";
}

export interface LcdMessageLeavePackageAtDoor {
  resetAt?: number | null;
  type: "LEAVE_PACKAGE_AT_DOOR";
}

export interface LcdMessageUnion {
  resetAt?: number | null;
  text?: string;
  type?: LcdMessageUnionType;
}

export type LcdMessageUnionType = "LEAVE_PACKAGE_AT_DOOR" | "DO_NOT_DISTURB" | "CUSTOM_MESSAGE" | "IMAGE" | OpenString;

export interface LeakSettings {
  isExternalEnabled?: boolean;
  isInternalEnabled?: boolean;
}

export interface LedSettings {
  floodLed: boolean;
  isEnabled: boolean;
  welcomeLed: boolean;
}

export interface Light {
  camera: string | null;
  guid: string | null;
  id: string;
  isDark: boolean;
  isLightForceEnabled: boolean;
  isLightOn: boolean;
  isPirMotionDetected: boolean;
  lastMotion: number | null;
  lightDeviceSettings: LightDeviceSettings;
  lightModeSettings: LightModeSettings;
  mac: string;
  modelKey: "light";
  name: string | null;
  state: DeviceState;
  type: string | null;
}

export interface LightDeviceSettings {
  isIndicatorEnabled?: boolean;
  ledLevel?: number;
  pirDuration?: number;
  pirSensitivity?: number;
}

export interface LightModeSettings {
  enableAt?: string;
  mode?: string;
}

export interface LightMotionEvent {
  device: string;
  id: string;
  modelKey: "event";
  start: number;
  type: "lightMotion";
}

export interface LightSettings {
  highThreshold?: number | null;
  isEnabled?: boolean;
  lowThreshold?: number | null;
  margin?: number;
}

export interface LightsPatchRequest {
  isLightForceEnabled?: boolean;
  lightDeviceSettings?: LightDeviceSettings;
  lightModeSettings?: LightModeSettings;
  name?: string;
}

export interface LinkStation {
  alarmHub?: AlarmHubStatus;
  guid: string | null;
  id: string;
  isAlarmHub: boolean;
  lastEvent: number | null;
  ledSettings: LinkStationLedSettings;
  mac: string;
  modelKey: "linkstation";
  name: string | null;
  state: DeviceState;
  threadState: LinkStationThreadState;
  type: string | null;
}

export interface LinkStationLedSettings {
  isEnabled: boolean;
}

export interface LinkStationThreadNetwork {
  channel: number | null;
  errorReason: string | null;
  extendedPanId: string | null;
  joinedDeviceCount: number;
  lastUpdatedAt: number;
  networkName: string | null;
  panId: string | null;
  role: LinkStationThreadNetworkRole | null;
  status: LinkStationThreadNetworkStatus;
}

export type LinkStationThreadNetworkRole = "disabled" | "detached" | "child" | "router" | "leader" | OpenString;

export type LinkStationThreadNetworkStatus = "ready" | "error" | OpenString;

export interface LinkStationThreadState {
  network: LinkStationThreadNetwork | null;
}

export interface LinkStationsPatchRequest {
  name?: string;
}

export interface Liveview {
  id: string;
  isDefault: boolean;
  isGlobal: boolean;
  layout: number;
  modelKey: "liveview";
  name: string;
  owner: string;
  slots: Array<LiveviewSlot>;
}

export interface LiveviewSlot {
  cameras: Array<string>;
  cycleInterval: number;
  cycleMode: LiveviewSlotCycleMode;
}

export type LiveviewSlotCycleMode = "motion" | "time" | OpenString;

export interface ModelUpdateEvent {
  item: unknown;
  type: string;
}

export interface MotionSettings {
  isEnabled?: boolean;
  sensitivity?: number;
  sensitivityWhenArmed?: number;
}

export interface NfcCardScannedEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata: NfcMetadata;
  modelKey: "event";
  start: number;
  type: "nfcCardScanned";
}

export interface NfcMetadata {
  nfc: NfcMetadataNfc;
}

export interface NfcMetadataNfc {
  ulpId: string | null;
}

export interface Nvr {
  armMode: NvrArmMode;
  doorbellSettings: DoorbellSettings;
  featureFlags: NvrFeatureFlags;
  guid: string | null;
  id: string;
  mac: string;
  modelKey: "nvr";
  name: string | null;
  type: string;
}

export interface NvrArmMode {
  armProfileId: string | null;
  armedAt: number | null;
  breachDetectedAt: number | null;
  breachEventCount: number;
  breachEventId: string | null;
  breachTriggerEventId: string | null;
  status: NvrArmModeStatus;
  willBeArmedAt: number | null;
}

export type NvrArmModeStatus = "arming" | "armed" | "breach" | "disabled" | OpenString;

export interface NvrFeatureFlags {
  useExternalAlarmManager: boolean;
}

export type ObjectType = "person" | "vehicle" | "package" | "licensePlate" | "face" | "animal" | OpenString;

export type OsdOverlayLocation = "topLeft" | "topMiddle" | "topRight" | "bottomLeft" | "bottomMiddle" | "bottomRight" | OpenString;

export interface OsdSettings {
  isDateEnabled: boolean;
  isDebugEnabled: boolean;
  isLogoEnabled: boolean;
  isNameEnabled: boolean;
  overlayLocation: OsdOverlayLocation;
}

export interface PosTransactionRequest {
  amount: number;
  currency?: string;
  externalId: string;
  lineItems?: Array<PosTransactionRequestLineItem>;
  location?: PosTransactionRequestLocation;
  paymentTypes?: Array<string>;
  timestamp?: number;
  type: PosTransactionRequestType;
}

export interface PosTransactionRequestLineItem {
  quantity: number;
  title: string;
}

export interface PosTransactionRequestLocation {
  id: string;
  name?: string;
}

export type PosTransactionRequestType = "sale" | "refund" | OpenString;

export interface PosTransactionResponse {
  created: boolean;
  eventId?: string;
}

export interface Relay {
  guid: string | null;
  id: string;
  inputs: Array<RelayInput>;
  ledSettings: RelayLedSettings;
  mac: string;
  modelKey: "relay";
  name: string | null;
  outputs: Array<RelayOutput>;
  state: DeviceState;
  type: string | null;
  wirelessConnectionState: WirelessConnectionState;
}

export interface RelayInput {
  actionOutputId: number | null;
  actionTrigger: RelayInputActionTrigger | null;
  actionType: RelayInputActionType | null;
  id: number;
  name: string | null;
  state: RelayInputState | null;
}

export type RelayInputActionTrigger = "switchedOn" | "switchedOff" | OpenString;

export type RelayInputActionType = "setOutputOn" | "setOutputOff" | "toggleOutput" | "followInput" | OpenString;

export interface RelayInputChangedEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata: RelayInputChangedEventMetadata;
  modelKey: "event";
  start: number;
  type: "relayInputChanged";
}

export interface RelayInputChangedEventMetadata {
  inputChannel: RelayInputChangedEventMetadataInputChannel;
  inputState: RelayInputChangedEventMetadataInputState;
}

export interface RelayInputChangedEventMetadataInputChannel {
  text: string;
}

export interface RelayInputChangedEventMetadataInputState {
  text: RelayInputChangedEventMetadataInputStateText;
}

export type RelayInputChangedEventMetadataInputStateText = "circuitClosed" | "circuitOpen" | OpenString;

export type RelayInputState = "on" | "off" | OpenString;

export interface RelayLedSettings {
  isEnabled: boolean;
}

export interface RelayOutput {
  delay: number | null;
  id: number;
  name: string | null;
  pulseDuration: number | null;
  rebootState: RelayOutputRebootState;
  state: RelayOutputState | null;
  type: RelayOutputType | null;
}

export type RelayOutputRebootState = "restore" | "on" | "off" | OpenString;

export type RelayOutputState = "on" | "off" | "offOtp" | OpenString;

export type RelayOutputType = "garageDoor" | "gate" | "valve" | "siren" | "custom" | OpenString;

export interface RelaysActivateOutputRequest {
  pulseDuration?: number;
  state?: RelaysActivateOutputRequestState;
}

export type RelaysActivateOutputRequestState = "on" | "off" | OpenString;

export interface RelaysPatchRequest {
  ledSettings?: RelaysPatchRequestLedSettings;
  name?: string;
}

export interface RelaysPatchRequestLedSettings {
  isEnabled?: boolean;
}

export interface RingEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  start: number;
  type: "ring";
}

export interface RingSettings {
  cameraId: string;
  repeatTimes: number;
  ringtoneId: string;
  volume: number;
}

export interface Sensor {
  alarmSettings: AlarmSettings;
  alarmTriggeredAt: number | null;
  armProfileIds: Array<string> | null;
  batteryStatus: BatteryStatus;
  externalLeakDetectedAt: number | null;
  featureFlags?: SensorFeatureFlags;
  glassBreakSettings: GlassBreakSettings;
  guid: string | null;
  hasCustomSensitivityWhenArmed: boolean;
  humiditySettings: HumiditySettings;
  id: string;
  isMotionDetected: boolean;
  isMountedIncorrectly: boolean | null;
  isOpened: boolean | null;
  leakDetectedAt: number | null;
  leakSettings: LeakSettings;
  lightSettings: LightSettings;
  mac: string;
  modelKey: "sensor";
  motionDetectedAt: number | null;
  motionSettings: MotionSettings;
  mountType: SensorMountType;
  name: string | null;
  openStatusChangedAt: number | null;
  scheduleMode: SensorScheduleMode;
  state: DeviceState;
  stats: SensorStats;
  tamperingDetectedAt: number | null;
  temperatureSettings: TemperatureSettings;
  type: string | null;
  wirelessConnectionState: WirelessConnectionState;
}

export interface SensorAlarmEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata: SensorAlarmEventMetadata;
  modelKey: "event";
  start: number;
  type: "sensorAlarm";
}

export interface SensorAlarmEventMetadata {
  alarmType: SensorAlarmEventMetadataAlarmType;
}

export interface SensorAlarmEventMetadataAlarmType {
  text: SensorAlarmEventMetadataAlarmTypeText;
}

export type SensorAlarmEventMetadataAlarmTypeText = "smoke" | "CO" | "glassBreak" | "sensorButtonPress" | "tamper" | "short" | "cut" | OpenString;

export interface SensorBatteryLowEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata: SensorBatteryLowEventMetadata;
  modelKey: "event";
  start: number;
  type: "sensorBatteryLow";
}

export interface SensorBatteryLowEventMetadata {
  sensorBatteryPercentage: SensorBatteryLowEventMetadataSensorBatteryPercentage;
}

export interface SensorBatteryLowEventMetadataSensorBatteryPercentage {
  number: number;
}

export interface SensorButtonPressedEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata: SensorButtonPressedEventMetadata;
  modelKey: "event";
  start: number;
  type: "sensorButtonPressed";
}

export interface SensorButtonPressedEventMetadata {
  button: SensorButtonPressedEventMetadataButton;
}

export interface SensorButtonPressedEventMetadataButton {
  text: SensorButtonPressedEventMetadataButtonText;
}

export type SensorButtonPressedEventMetadataButtonText = "function" | "alarmHubButton" | "arm" | "disarm" | "night" | "panic" | "left" | "right" | "input1" | "input2" | "main" | OpenString;

export interface SensorClosedEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata: SensorClosedEventMetadata;
  modelKey: "event";
  start: number;
  type: "sensorClosed";
}

export interface SensorClosedEventMetadata {
  sensorMountType: SensorClosedEventMetadataSensorMountType;
}

export interface SensorClosedEventMetadataSensorMountType {
  text: SensorMountType;
}

export interface SensorCoFaultEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  start: number;
  type: "sensorCoFault";
}

export interface SensorExtremeValueEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata: SensorExtremeValueEventMetadata;
  modelKey: "event";
  start: number;
  type: "sensorExtremeValues";
}

export interface SensorExtremeValueEventMetadata {
  sensorType: SensorExtremeValueEventMetadataSensorType;
  sensorValue: SensorExtremeValueEventMetadataSensorValue;
  status: SensorExtremeValueEventMetadataStatus;
}

export interface SensorExtremeValueEventMetadataSensorType {
  text: SensorExtremeValueEventMetadataSensorTypeText;
}

export type SensorExtremeValueEventMetadataSensorTypeText = "temperature" | "light" | "humidity" | "aqi" | "vape" | "tvoc" | "pm1p0" | "pm2p5" | "pm4p0" | "pm10p0" | "nox" | "co2" | "voc" | OpenString;

export interface SensorExtremeValueEventMetadataSensorValue {
  text: number;
}

export interface SensorExtremeValueEventMetadataStatus {
  text: SensorStatus;
}

export interface SensorFeatureFlags {
  humidity?: SensorIntegrationFeatureCapability;
  light?: SensorIntegrationFeatureCapability;
  motion?: SensorIntegrationFeatureCapability;
  open?: SensorIntegrationFeatureCapability;
  smoke?: SensorIntegrationFeatureCapability;
  tamper?: SensorIntegrationFeatureCapability;
  temperature?: SensorIntegrationFeatureCapability;
  waterLeak?: SensorIntegrationFeatureCapability;
}

export interface SensorIntegrationFeatureCapability {
  channelCount: number;
}

export interface SensorMotionEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  start: number;
  type: "sensorMotion";
}

export type SensorMountType = "door" | "window" | "garage" | "leak" | "none" | OpenString;

export interface SensorOpenEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata: SensorOpenEventMetadata;
  modelKey: "event";
  start: number;
  type: "sensorOpened";
}

export interface SensorOpenEventMetadata {
  sensorMountType: SensorOpenEventMetadataSensorMountType;
}

export interface SensorOpenEventMetadataSensorMountType {
  text: SensorMountType;
}

export type SensorScheduleMode = "always" | "when_armed" | OpenString;

export interface SensorSmokeBatteryLowEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  start: number;
  type: "sensorSmokeBatteryLow";
}

export interface SensorSmokeEndOfLifeEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  start: number;
  type: "sensorSmokeEndOfLife";
}

export interface SensorSmokeFaultEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  start: number;
  type: "sensorSmokeFault";
}

export interface SensorSmokeNeedsCleaningEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  start: number;
  type: "sensorSmokeNeedsCleaning";
}

export interface SensorSmokeTestEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata: SensorSmokeTestEventMetadata;
  modelKey: "event";
  start: number;
  type: "sensorSmokeTest";
}

export interface SensorSmokeTestEventMetadata {
  source?: SensorSmokeTestEventMetadataSource;
}

export type SensorSmokeTestEventMetadataSource = "remote" | "local" | OpenString;

export interface SensorStats {
  humidity?: SensorStatsHumidity;
  light?: SensorStatsLight;
  temperature?: SensorStatsTemperature;
}

export interface SensorStatsHumidity {
  status?: SensorStatus;
  value?: number | null;
}

export interface SensorStatsLight {
  status?: SensorStatus;
  value?: number | null;
}

export interface SensorStatsTemperature {
  status?: SensorStatus;
  value?: number | null;
}

export type SensorStatus = "neutral" | "low" | "safe" | "high" | "unknown" | OpenString;

export interface SensorTamperEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  start: number;
  type: "sensorTamper";
}

export interface SensorVapeEvent {
  device: string;
  end?: number | null;
  id: string;
  modelKey: "event";
  start: number;
  type: "sensorVape";
}

export interface SensorWaterLeakEvent {
  device: string;
  end?: number | null;
  id: string;
  metadata: SensorWaterLeakEventMetadata;
  modelKey: "event";
  start: number;
  type: "sensorWaterLeak";
}

export interface SensorWaterLeakEventMetadata {
  sensorMountType: SensorWaterLeakEventMetadataSensorMountType;
}

export interface SensorWaterLeakEventMetadataSensorMountType {
  text: SensorMountType;
}

export interface SensorsPatchRequest {
  alarmSettings?: AlarmSettings;
  armProfileIds?: Array<string> | null;
  glassBreakSettings?: GlassBreakSettings;
  hasCustomSensitivityWhenArmed?: boolean;
  humiditySettings?: HumiditySettings;
  lightSettings?: LightSettings;
  motionSettings?: MotionSettings;
  name?: string;
  scheduleMode?: SensorsPatchRequestScheduleMode;
  temperatureSettings?: TemperatureSettings;
}

export type SensorsPatchRequestScheduleMode = "always" | "when_armed" | OpenString;

export interface SignalState {
  signalQuality: number | null;
  signalStrength: number | null;
}

export interface Siren {
  connectionType: SirenConnectionType;
  guid: string | null;
  id: string;
  ledSettings: SirenLedSettingsExternal;
  mac: string;
  modelKey: "siren";
  name: string | null;
  sirenStatus: SirenStatus;
  state: DeviceState;
  type: string | null;
  volume: number;
  wirelessConnectionState: WirelessConnectionState;
}

export type SirenConnectionType = "ucp4" | "lora" | OpenString;

export interface SirenLedSettingsExternal {
  isEnabled: boolean;
}

export interface SirenStatus {
  activatedAt: number | null;
  duration: number | null;
  isActive: boolean;
}

export interface SirensPatchRequest {
  ledSettings?: SirenLedSettingsExternal;
  name?: string;
  volume?: number;
}

export interface SirensPlayRequest {
  duration?: number;
}

export interface SirensTestSoundRequest {
  volume?: number;
}

export interface SmartDetectSettings {
  audioTypes: Array<AudioType>;
  objectTypes: Array<ObjectType>;
}

export type SnapshotChannel = "main" | "package" | OpenString;

export interface Speaker {
  featureFlags: SpeakerFeatureFlags;
  guid: string | null;
  id: string;
  isMicEnabled: boolean;
  mac: string;
  micVolume: number;
  modelKey: "speaker";
  name: string | null;
  speakerState: SpeakerState;
  state: DeviceState;
  type: string | null;
  volume: number;
}

export interface SpeakerFeatureFlags {
  hasMic: boolean;
}

export interface SpeakerState {
  mode: SpeakerStateMode;
  status: SpeakerStateStatus;
}

export type SpeakerStateMode = "listen" | "talk" | OpenString;

export type SpeakerStateStatus = "idle" | "streaming" | "playing" | "tts_playing" | "uploading" | OpenString;

export interface SpeakersPatchRequest {
  isMicEnabled?: boolean;
  micVolume?: number;
  name?: string;
  volume?: number;
}

export interface SpeakersTestSoundRequest {
  volume?: number;
}

export interface TalkbackSession {
  bitsPerSample: number;
  codec: string;
  samplingRate: number;
  url: string;
}

export interface TemperatureSettings {
  highThreshold?: number | null;
  isEnabled?: boolean;
  lowThreshold?: number | null;
  margin?: number;
}

export interface UlpUser {
  email: string;
  firstName: string;
  fullName: string;
  id: string;
  lastName: string;
  modelKey: "ulpUser";
  status: UlpUserStatus;
}

export type UlpUserStatus = "ACTIVE" | "DEACTIVATED" | OpenString;

export interface User {
  email: string | null;
  firstName: string | null;
  id: string;
  lastName: string | null;
  modelKey: "user";
  name: string;
  ucoreUserId: string | null;
}

export type VideoMode = "default" | "highFps" | "sport" | "slowShutter" | "lprReflex" | "lprNoneReflex" | "antiFlicker" | OpenString;

export interface Viewer {
  guid: string | null;
  id: string;
  liveview: string | null;
  mac: string;
  modelKey: "viewer";
  name: string | null;
  state: DeviceState;
  streamLimit: number;
  type: string | null;
}

export interface ViewersPatchRequest {
  liveview?: string | null;
  name?: string;
}

export interface WirelessBatteryStatus {
  isLow: boolean;
  percentage: number | null;
}

export interface WirelessConnectionState {
  batteryStatus: WirelessBatteryStatus;
  bridge: string | null;
  signalState: SignalState;
}
