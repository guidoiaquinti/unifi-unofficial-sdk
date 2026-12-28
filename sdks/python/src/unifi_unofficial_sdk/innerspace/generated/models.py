# Code generated from the official UniFi InnerSpace API v1.3.23. DO NOT EDIT.
from __future__ import annotations

from enum import Enum
from typing import Any, Union

from ...core import Download, Model, UnknownVariant
from ...core.model import UNSET, Unset, decode_variant, list_of, map_of, open_enum

API_VERSION = "v1.3.23"


class AccessPoint(Model):
    """AccessPoint object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        azimuth: float,
        floor_plan_id: str,
        height: float,
        id: str,
        mac: str | None,
        model: str,
        mount: AccessPointMount | str | None,
        name: str,
        serial: str | None,
        status: AccessPointStatus | str,
        x: float,
        y: float,
    ) -> None:
        super().__init__(
            {
                "azimuth": azimuth,
                "floor_plan_id": floor_plan_id,
                "height": height,
                "id": id,
                "mac": mac,
                "model": model,
                "mount": mount,
                "name": name,
                "serial": serial,
                "status": status,
                "x": x,
                "y": y,
            }
        )

    @property
    def azimuth(self) -> float:
        return self._required("azimuth")

    @property
    def floor_plan_id(self) -> str:
        return self._required("floor_plan_id")

    @property
    def height(self) -> float:
        return self._required("height")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def mac(self) -> str | None:
        return self._required("mac")

    @property
    def model(self) -> str:
        return self._required("model")

    @property
    def mount(self) -> AccessPointMount | str | None:
        return self._required("mount", open_enum(AccessPointMount))

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def serial(self) -> str | None:
        return self._required("serial")

    @property
    def status(self) -> AccessPointStatus | str:
        return self._required("status", open_enum(AccessPointStatus))

    @property
    def x(self) -> float:
        return self._required("x")

    @property
    def y(self) -> float:
        return self._required("y")


class AccessPointList(Model):
    """AccessPointList object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        access_points: list[AccessPoint],
    ) -> None:
        super().__init__(
            {
                "access_points": access_points,
            }
        )

    @property
    def access_points(self) -> list[AccessPoint]:
        return self._required("access_points", list_of(AccessPoint.from_raw))


class AccessPointMount(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CEILING = "ceiling"
    WALL = "wall"
    RACK = "rack"
    FLOOR = "floor"


class AccessPointStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ONLINE = "online"
    OFFLINE = "offline"


class AttenuationObjectType(Model):
    """AttenuationObjectType object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        name: str,
        project_id: str,
    ) -> None:
        super().__init__(
            {
                "id": id,
                "name": name,
                "projectId": project_id,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def project_id(self) -> str:
        return self._required("projectId")


class FloorPlan(Model):
    """FloorPlan object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        name: str,
        floor_number: float | Unset = UNSET,
        height: float | Unset = UNSET,
        image_url: str | Unset = UNSET,
        origin_x: float | Unset = UNSET,
        origin_y: float | Unset = UNSET,
        ppm: float | Unset = UNSET,
        site_id: str | Unset = UNSET,
        width: float | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "floor_number": floor_number,
                "height": height,
                "id": id,
                "image_url": image_url,
                "name": name,
                "origin_x": origin_x,
                "origin_y": origin_y,
                "ppm": ppm,
                "site_id": site_id,
                "width": width,
            }
        )

    @property
    def floor_number(self) -> float | None:
        return self._optional("floor_number")

    @property
    def height(self) -> float | None:
        return self._optional("height")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def image_url(self) -> str | None:
        return self._optional("image_url")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def origin_x(self) -> float | None:
        return self._optional("origin_x")

    @property
    def origin_y(self) -> float | None:
        return self._optional("origin_y")

    @property
    def ppm(self) -> float | None:
        return self._optional("ppm")

    @property
    def site_id(self) -> str | None:
        return self._optional("site_id")

    @property
    def width(self) -> float | None:
        return self._optional("width")


class FloorPlanList(Model):
    """FloorPlanList object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        floor_plans: list[FloorPlan],
    ) -> None:
        super().__init__(
            {
                "floor_plans": floor_plans,
            }
        )

    @property
    def floor_plans(self) -> list[FloorPlan]:
        return self._required("floor_plans", list_of(FloorPlan.from_raw))


class GetProjectMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    N3_D = "3D"
    N2_D = "2D"


class Inventory(Model):
    """Inventory object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        devices: list[InventoryDevice],
    ) -> None:
        super().__init__(
            {
                "devices": devices,
            }
        )

    @property
    def devices(self) -> list[InventoryDevice]:
        return self._required("devices", list_of(InventoryDevice.from_raw))


class InventoryDevice(Model):
    """InventoryDevice object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        mac: str | None,
        model: str,
        name: str,
        serial: str | None,
    ) -> None:
        super().__init__(
            {
                "id": id,
                "mac": mac,
                "model": model,
                "name": name,
                "serial": serial,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def mac(self) -> str | None:
        return self._required("mac")

    @property
    def model(self) -> str:
        return self._required("model")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def serial(self) -> str | None:
        return self._required("serial")


class Plan(Model):
    """Plan object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        attenuation: float | None,
        created_at: str,
        id: str,
        location: PlanLocation | None,
        ordering: float,
        project_id: str,
        title: str,
        type: PlanType | str,
        updated_at: str,
        site_id: str | None | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "attenuation": attenuation,
                "createdAt": created_at,
                "id": id,
                "location": location,
                "ordering": ordering,
                "projectId": project_id,
                "siteId": site_id,
                "title": title,
                "type": type,
                "updatedAt": updated_at,
            }
        )

    @property
    def attenuation(self) -> float | None:
        return self._required("attenuation")

    @property
    def created_at(self) -> str:
        return self._required("createdAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def location(self) -> PlanLocation | None:
        return self._required("location", PlanLocation.from_raw)

    @property
    def ordering(self) -> float:
        return self._required("ordering")

    @property
    def project_id(self) -> str:
        return self._required("projectId")

    @property
    def site_id(self) -> str | None:
        return self._optional("siteId")

    @property
    def title(self) -> str:
        return self._required("title")

    @property
    def type(self) -> PlanType | str:
        return self._required("type", open_enum(PlanType))

    @property
    def updated_at(self) -> str:
        return self._required("updatedAt")


class PlanLocation(Model):
    """PlanLocation object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        latitude: float,
        longitude: float,
        zoom: float,
    ) -> None:
        super().__init__(
            {
                "latitude": latitude,
                "longitude": longitude,
                "zoom": zoom,
            }
        )

    @property
    def latitude(self) -> float:
        return self._required("latitude")

    @property
    def longitude(self) -> float:
        return self._required("longitude")

    @property
    def zoom(self) -> float:
        return self._required("zoom")


class PlanType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    REAL = "real"
    BLANK = "blank"
    SAMPLE = "sample"
    GEO = "geo"


class Product(Model):
    """Product object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        sku: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "id": id,
                "sku": sku,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def sku(self) -> str | None:
        return self._optional("sku")


class Project(Model):
    """Project object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        created_at: str,
        id: str,
        title: str,
        updated_at: str,
    ) -> None:
        super().__init__(
            {
                "createdAt": created_at,
                "id": id,
                "title": title,
                "updatedAt": updated_at,
            }
        )

    @property
    def created_at(self) -> str:
        return self._required("createdAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def title(self) -> str:
        return self._required("title")

    @property
    def updated_at(self) -> str:
        return self._required("updatedAt")


class ProjectData(Model):
    """ProjectData object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        attenuation_object_types: list[AttenuationObjectType],
        plans: list[Plan],
        products: list[Product],
        project: Project,
        shapes: list[Shape],
        wall_types: list[WallType],
    ) -> None:
        super().__init__(
            {
                "attenuationObjectTypes": attenuation_object_types,
                "plans": plans,
                "products": products,
                "project": project,
                "shapes": shapes,
                "wallTypes": wall_types,
            }
        )

    @property
    def attenuation_object_types(self) -> list[AttenuationObjectType]:
        return self._required("attenuationObjectTypes", list_of(AttenuationObjectType.from_raw))

    @property
    def plans(self) -> list[Plan]:
        return self._required("plans", list_of(Plan.from_raw))

    @property
    def products(self) -> list[Product]:
        return self._required("products", list_of(Product.from_raw))

    @property
    def project(self) -> Project:
        return self._required("project", Project.from_raw)

    @property
    def shapes(self) -> list[Shape]:
        return self._required("shapes", list_of(decode_shape))

    @property
    def wall_types(self) -> list[WallType]:
        return self._required("wallTypes", list_of(WallType.from_raw))


class ProjectResponse(Model):
    """ProjectResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        data: ProjectData,
    ) -> None:
        super().__init__(
            {
                "data": data,
            }
        )

    @property
    def data(self) -> ProjectData:
        return self._required("data", ProjectData.from_raw)


def decode_shape(raw: Any) -> Shape:
    return decode_variant(
        raw,
        "type",
        {
            "attenuationObject": ShapeAttenuationObject,
            "calibration": ShapeCalibration,
            "device": ShapeDevice,
            "map": ShapeMap,
            "scale": ShapeScale,
            "wall": ShapeWall,
        },
    )


class ShapeAttenuationObject(Model):
    """ShapeAttenuationObject object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        plan_id: str | None,
        position: list[ShapeAttenuationObjectPosition],
        project_id: str,
        status: float,
        variant: ShapeAttenuationObjectVariant | str,
        attenuation_object_type_id: str | None | Unset = UNSET,
        created_at: str | Unset = UNSET,
        type: str = "attenuationObject",
        updated_at: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "attenuationObjectTypeId": attenuation_object_type_id,
                "createdAt": created_at,
                "id": id,
                "planId": plan_id,
                "position": position,
                "projectId": project_id,
                "status": status,
                "type": type,
                "updatedAt": updated_at,
                "variant": variant,
            }
        )

    @property
    def attenuation_object_type_id(self) -> str | None:
        return self._optional("attenuationObjectTypeId")

    @property
    def created_at(self) -> str | None:
        return self._optional("createdAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def plan_id(self) -> str | None:
        return self._required("planId")

    @property
    def position(self) -> list[ShapeAttenuationObjectPosition]:
        return self._required("position", list_of(ShapeAttenuationObjectPosition.from_raw))

    @property
    def project_id(self) -> str:
        return self._required("projectId")

    @property
    def status(self) -> float:
        return self._required("status")

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def updated_at(self) -> str | None:
        return self._optional("updatedAt")

    @property
    def variant(self) -> ShapeAttenuationObjectVariant | str:
        return self._required("variant", open_enum(ShapeAttenuationObjectVariant))


class ShapeAttenuationObjectPosition(Model):
    """ShapeAttenuationObjectPosition object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        x: float,
        y: float,
        z: float,
    ) -> None:
        super().__init__(
            {
                "x": x,
                "y": y,
                "z": z,
            }
        )

    @property
    def x(self) -> float:
        return self._required("x")

    @property
    def y(self) -> float:
        return self._required("y")

    @property
    def z(self) -> float:
        return self._required("z")


class ShapeAttenuationObjectVariant(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CUSTOM = "custom"
    CAR = "car"
    CUBICLES = "cubicles"
    ELEVATOR = "elevator"
    FOLIAGE_HEAVY = "foliage_heavy"
    FOLIAGE_LIGHT = "foliage_light"
    HUMAN_CROWD = "human_crowd"
    MACHINERY = "machinery"
    SERVER_RACK = "server_rack"
    SHELF_SMALL = "shelf_small"
    SHELF_MEDIUM = "shelf_medium"
    SHELF_WAREHOUSE = "shelf_warehouse"
    TRUCK = "truck"


class ShapeCalibration(Model):
    """ShapeCalibration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device_id: str,
        id: str,
        plan_id: str | None,
        position: list[ShapeCalibrationPosition],
        project_id: str,
        status: float,
        video_position: list[ShapeCalibrationVideoPosition],
        created_at: str | Unset = UNSET,
        type: str = "calibration",
        updated_at: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "createdAt": created_at,
                "deviceId": device_id,
                "id": id,
                "planId": plan_id,
                "position": position,
                "projectId": project_id,
                "status": status,
                "type": type,
                "updatedAt": updated_at,
                "videoPosition": video_position,
            }
        )

    @property
    def created_at(self) -> str | None:
        return self._optional("createdAt")

    @property
    def device_id(self) -> str:
        return self._required("deviceId")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def plan_id(self) -> str | None:
        return self._required("planId")

    @property
    def position(self) -> list[ShapeCalibrationPosition]:
        return self._required("position", list_of(ShapeCalibrationPosition.from_raw))

    @property
    def project_id(self) -> str:
        return self._required("projectId")

    @property
    def status(self) -> float:
        return self._required("status")

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def updated_at(self) -> str | None:
        return self._optional("updatedAt")

    @property
    def video_position(self) -> list[ShapeCalibrationVideoPosition]:
        return self._required("videoPosition", list_of(ShapeCalibrationVideoPosition.from_raw))


class ShapeCalibrationPosition(Model):
    """ShapeCalibrationPosition object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        x: float,
        y: float,
        z: float,
    ) -> None:
        super().__init__(
            {
                "x": x,
                "y": y,
                "z": z,
            }
        )

    @property
    def x(self) -> float:
        return self._required("x")

    @property
    def y(self) -> float:
        return self._required("y")

    @property
    def z(self) -> float:
        return self._required("z")


class ShapeCalibrationVideoPosition(Model):
    """ShapeCalibrationVideoPosition object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        x: float,
        y: float,
        z: float,
    ) -> None:
        super().__init__(
            {
                "x": x,
                "y": y,
                "z": z,
            }
        )

    @property
    def x(self) -> float:
        return self._required("x")

    @property
    def y(self) -> float:
        return self._required("y")

    @property
    def z(self) -> float:
        return self._required("z")


class ShapeDevice(Model):
    """ShapeDevice object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        antenna: ShapeDeviceAntenna | str | None,
        id: str,
        mount: ShapeDeviceMount | str | None,
        plan_id: str | None,
        position: list[ShapeDevicePosition],
        product_id: str,
        project_id: str,
        rack_id: str | None,
        rack_order: list[float] | None,
        rotation: ShapeDeviceRotation,
        status: float,
        title: str,
        child_index: float | None | Unset = UNSET,
        created_at: str | Unset = UNSET,
        location: list[float] | None | Unset = UNSET,
        meta: ShapeDeviceMeta | Unset = UNSET,
        parent_id: str | None | Unset = UNSET,
        type: str = "device",
        updated_at: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "antenna": antenna,
                "childIndex": child_index,
                "createdAt": created_at,
                "id": id,
                "location": location,
                "meta": meta,
                "mount": mount,
                "parentId": parent_id,
                "planId": plan_id,
                "position": position,
                "productId": product_id,
                "projectId": project_id,
                "rackId": rack_id,
                "rackOrder": rack_order,
                "rotation": rotation,
                "status": status,
                "title": title,
                "type": type,
                "updatedAt": updated_at,
            }
        )

    @property
    def antenna(self) -> ShapeDeviceAntenna | str | None:
        return self._required("antenna", open_enum(ShapeDeviceAntenna))

    @property
    def child_index(self) -> float | None:
        return self._optional("childIndex")

    @property
    def created_at(self) -> str | None:
        return self._optional("createdAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def location(self) -> list[float] | None:
        return self._optional("location")

    @property
    def meta(self) -> ShapeDeviceMeta | None:
        return self._optional("meta", ShapeDeviceMeta.from_raw)

    @property
    def mount(self) -> ShapeDeviceMount | str | None:
        return self._required("mount", open_enum(ShapeDeviceMount))

    @property
    def parent_id(self) -> str | None:
        return self._optional("parentId")

    @property
    def plan_id(self) -> str | None:
        return self._required("planId")

    @property
    def position(self) -> list[ShapeDevicePosition]:
        return self._required("position", list_of(ShapeDevicePosition.from_raw))

    @property
    def product_id(self) -> str:
        return self._required("productId")

    @property
    def project_id(self) -> str:
        return self._required("projectId")

    @property
    def rack_id(self) -> str | None:
        return self._required("rackId")

    @property
    def rack_order(self) -> list[float] | None:
        return self._required("rackOrder")

    @property
    def rotation(self) -> ShapeDeviceRotation:
        return self._required("rotation", ShapeDeviceRotation.from_raw)

    @property
    def status(self) -> float:
        return self._required("status")

    @property
    def title(self) -> str:
        return self._required("title")

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def updated_at(self) -> str | None:
        return self._optional("updatedAt")


class ShapeDeviceAntenna(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    BUILT_IN = "builtIn"
    OMNI = "omni"
    PANEL = "panel"
    WIDE = "wide"
    NARROW = "narrow"
    DUAL = "dual"
    STUB = "stub"
    TERMINAL = "terminal"
    HIGH_GAIN = "highGain"


class ShapeDeviceMeta(Model):
    """ShapeDeviceMeta object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ip: str | Unset = UNSET,
        mac: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "ip": ip,
                "mac": mac,
            }
        )

    @property
    def ip(self) -> str | None:
        return self._optional("ip")

    @property
    def mac(self) -> str | None:
        return self._optional("mac")


class ShapeDeviceMount(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CEILING = "ceiling"
    WALL = "wall"
    RACK = "rack"
    FLOOR = "floor"


class ShapeDevicePosition(Model):
    """ShapeDevicePosition object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        x: float,
        y: float,
        z: float,
    ) -> None:
        super().__init__(
            {
                "x": x,
                "y": y,
                "z": z,
            }
        )

    @property
    def x(self) -> float:
        return self._required("x")

    @property
    def y(self) -> float:
        return self._required("y")

    @property
    def z(self) -> float:
        return self._required("z")


class ShapeDeviceRotation(Model):
    """ShapeDeviceRotation object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        base: ShapeDeviceRotationBase,
        pov: ShapeDeviceRotationPov,
    ) -> None:
        super().__init__(
            {
                "base": base,
                "pov": pov,
            }
        )

    @property
    def base(self) -> ShapeDeviceRotationBase:
        return self._required("base", ShapeDeviceRotationBase.from_raw)

    @property
    def pov(self) -> ShapeDeviceRotationPov:
        return self._required("pov", ShapeDeviceRotationPov.from_raw)


class ShapeDeviceRotationBase(Model):
    """ShapeDeviceRotationBase object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        w: float,
        x: float,
        y: float,
        z: float,
    ) -> None:
        super().__init__(
            {
                "w": w,
                "x": x,
                "y": y,
                "z": z,
            }
        )

    @property
    def w(self) -> float:
        return self._required("w")

    @property
    def x(self) -> float:
        return self._required("x")

    @property
    def y(self) -> float:
        return self._required("y")

    @property
    def z(self) -> float:
        return self._required("z")


class ShapeDeviceRotationPov(Model):
    """ShapeDeviceRotationPov object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        w: float,
        x: float,
        y: float,
        z: float,
    ) -> None:
        super().__init__(
            {
                "w": w,
                "x": x,
                "y": y,
                "z": z,
            }
        )

    @property
    def w(self) -> float:
        return self._required("w")

    @property
    def x(self) -> float:
        return self._required("x")

    @property
    def y(self) -> float:
        return self._required("y")

    @property
    def z(self) -> float:
        return self._required("z")


class ShapeMap(Model):
    """ShapeMap object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        opacity: float,
        plan_id: str | None,
        position: list[ShapeMapPosition],
        project_id: str,
        rotation: float,
        scale: ShapeMapScale,
        status: float,
        url_image: str,
        url_model: str | None,
        additional_bin_url: str | None | Unset = UNSET,
        additional_zip_url: str | None | Unset = UNSET,
        created_at: str | Unset = UNSET,
        type: str = "map",
        updated_at: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "additionalBinUrl": additional_bin_url,
                "additionalZipUrl": additional_zip_url,
                "createdAt": created_at,
                "id": id,
                "opacity": opacity,
                "planId": plan_id,
                "position": position,
                "projectId": project_id,
                "rotation": rotation,
                "scale": scale,
                "status": status,
                "type": type,
                "updatedAt": updated_at,
                "urlImage": url_image,
                "urlModel": url_model,
            }
        )

    @property
    def additional_bin_url(self) -> str | None:
        return self._optional("additionalBinUrl")

    @property
    def additional_zip_url(self) -> str | None:
        return self._optional("additionalZipUrl")

    @property
    def created_at(self) -> str | None:
        return self._optional("createdAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def opacity(self) -> float:
        return self._required("opacity")

    @property
    def plan_id(self) -> str | None:
        return self._required("planId")

    @property
    def position(self) -> list[ShapeMapPosition]:
        return self._required("position", list_of(ShapeMapPosition.from_raw))

    @property
    def project_id(self) -> str:
        return self._required("projectId")

    @property
    def rotation(self) -> float:
        return self._required("rotation")

    @property
    def scale(self) -> ShapeMapScale:
        return self._required("scale", ShapeMapScale.from_raw)

    @property
    def status(self) -> float:
        return self._required("status")

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def updated_at(self) -> str | None:
        return self._optional("updatedAt")

    @property
    def url_image(self) -> str:
        return self._required("urlImage")

    @property
    def url_model(self) -> str | None:
        return self._required("urlModel")


class ShapeMapPosition(Model):
    """ShapeMapPosition object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        x: float,
        y: float,
        z: float,
    ) -> None:
        super().__init__(
            {
                "x": x,
                "y": y,
                "z": z,
            }
        )

    @property
    def x(self) -> float:
        return self._required("x")

    @property
    def y(self) -> float:
        return self._required("y")

    @property
    def z(self) -> float:
        return self._required("z")


class ShapeMapScale(Model):
    """ShapeMapScale object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        x: float,
        y: float,
        z: float,
    ) -> None:
        super().__init__(
            {
                "x": x,
                "y": y,
                "z": z,
            }
        )

    @property
    def x(self) -> float:
        return self._required("x")

    @property
    def y(self) -> float:
        return self._required("y")

    @property
    def z(self) -> float:
        return self._required("z")


class ShapeScale(Model):
    """ShapeScale object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        computed_scale: float | None,
        default_height: bool,
        default_scale: bool,
        height: float | None,
        id: str,
        plan_id: str | None,
        position: list[ShapeScalePosition],
        project_id: str,
        scale: float | None,
        status: float,
        created_at: str | Unset = UNSET,
        type: str = "scale",
        updated_at: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "computedScale": computed_scale,
                "createdAt": created_at,
                "defaultHeight": default_height,
                "defaultScale": default_scale,
                "height": height,
                "id": id,
                "planId": plan_id,
                "position": position,
                "projectId": project_id,
                "scale": scale,
                "status": status,
                "type": type,
                "updatedAt": updated_at,
            }
        )

    @property
    def computed_scale(self) -> float | None:
        return self._required("computedScale")

    @property
    def created_at(self) -> str | None:
        return self._optional("createdAt")

    @property
    def default_height(self) -> bool:
        return self._required("defaultHeight")

    @property
    def default_scale(self) -> bool:
        return self._required("defaultScale")

    @property
    def height(self) -> float | None:
        return self._required("height")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def plan_id(self) -> str | None:
        return self._required("planId")

    @property
    def position(self) -> list[ShapeScalePosition]:
        return self._required("position", list_of(ShapeScalePosition.from_raw))

    @property
    def project_id(self) -> str:
        return self._required("projectId")

    @property
    def scale(self) -> float | None:
        return self._required("scale")

    @property
    def status(self) -> float:
        return self._required("status")

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def updated_at(self) -> str | None:
        return self._optional("updatedAt")


class ShapeScalePosition(Model):
    """ShapeScalePosition object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        x: float,
        y: float,
        z: float,
    ) -> None:
        super().__init__(
            {
                "x": x,
                "y": y,
                "z": z,
            }
        )

    @property
    def x(self) -> float:
        return self._required("x")

    @property
    def y(self) -> float:
        return self._required("y")

    @property
    def z(self) -> float:
        return self._required("z")


class ShapeWall(Model):
    """ShapeWall object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        plan_id: str | None,
        position: list[ShapeWallPosition],
        project_id: str,
        status: float,
        variant: ShapeWallVariant | str,
        created_at: str | Unset = UNSET,
        original_position: list[ShapeWallOriginalPosition] | None | Unset = UNSET,
        type: str = "wall",
        updated_at: str | Unset = UNSET,
        wall_type_id: str | None | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "createdAt": created_at,
                "id": id,
                "originalPosition": original_position,
                "planId": plan_id,
                "position": position,
                "projectId": project_id,
                "status": status,
                "type": type,
                "updatedAt": updated_at,
                "variant": variant,
                "wallTypeId": wall_type_id,
            }
        )

    @property
    def created_at(self) -> str | None:
        return self._optional("createdAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def original_position(self) -> list[ShapeWallOriginalPosition] | None:
        return self._optional("originalPosition", list_of(ShapeWallOriginalPosition.from_raw))

    @property
    def plan_id(self) -> str | None:
        return self._required("planId")

    @property
    def position(self) -> list[ShapeWallPosition]:
        return self._required("position", list_of(ShapeWallPosition.from_raw))

    @property
    def project_id(self) -> str:
        return self._required("projectId")

    @property
    def status(self) -> float:
        return self._required("status")

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def updated_at(self) -> str | None:
        return self._optional("updatedAt")

    @property
    def variant(self) -> ShapeWallVariant | str:
        return self._required("variant", open_enum(ShapeWallVariant))

    @property
    def wall_type_id(self) -> str | None:
        return self._optional("wallTypeId")


class ShapeWallOriginalPosition(Model):
    """ShapeWallOriginalPosition object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        x: float,
        y: float,
        z: float,
    ) -> None:
        super().__init__(
            {
                "x": x,
                "y": y,
                "z": z,
            }
        )

    @property
    def x(self) -> float:
        return self._required("x")

    @property
    def y(self) -> float:
        return self._required("y")

    @property
    def z(self) -> float:
        return self._required("z")


class ShapeWallPosition(Model):
    """ShapeWallPosition object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        x: float,
        y: float,
        z: float,
    ) -> None:
        super().__init__(
            {
                "x": x,
                "y": y,
                "z": z,
            }
        )

    @property
    def x(self) -> float:
        return self._required("x")

    @property
    def y(self) -> float:
        return self._required("y")

    @property
    def z(self) -> float:
        return self._required("z")


class ShapeWallVariant(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONCRETE = "concrete"
    DRYWALL = "drywall"
    DRYWALL_HEAVY = "drywall_heavy"
    GLASS = "glass"
    GLASS_THIN = "glass_thin"
    BRICK = "brick"
    METAL = "metal"
    WOOD = "wood"
    DOOR_WOOD = "door_wood"
    DOOR_METAL = "door_metal"
    DOOR_GLASS = "door_glass"
    WINDOW_1_PANE = "window_1_pane"
    WINDOW_2_PANE = "window_2_pane"
    WINDOW_3_PANE = "window_3_pane"
    CUSTOM = "custom"


class Switch(Model):
    """Switch object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        floor_plan_id: str,
        id: str,
        mac: str | None,
        model: str,
        name: str,
        serial: str | None,
        status: SwitchStatus | str,
        x: float,
        y: float,
        type: str = "switch",
    ) -> None:
        super().__init__(
            {
                "floor_plan_id": floor_plan_id,
                "id": id,
                "mac": mac,
                "model": model,
                "name": name,
                "serial": serial,
                "status": status,
                "type": type,
                "x": x,
                "y": y,
            }
        )

    @property
    def floor_plan_id(self) -> str:
        return self._required("floor_plan_id")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def mac(self) -> str | None:
        return self._required("mac")

    @property
    def model(self) -> str:
        return self._required("model")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def serial(self) -> str | None:
        return self._required("serial")

    @property
    def status(self) -> SwitchStatus | str:
        return self._required("status", open_enum(SwitchStatus))

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def x(self) -> float:
        return self._required("x")

    @property
    def y(self) -> float:
        return self._required("y")


class SwitchList(Model):
    """SwitchList object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        switches: list[Switch],
    ) -> None:
        super().__init__(
            {
                "switches": switches,
            }
        )

    @property
    def switches(self) -> list[Switch]:
        return self._required("switches", list_of(Switch.from_raw))


class SwitchStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ONLINE = "online"
    OFFLINE = "offline"


class WallType(Model):
    """WallType object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        name: str,
        project_id: str,
    ) -> None:
        super().__init__(
            {
                "id": id,
                "name": name,
                "projectId": project_id,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def project_id(self) -> str:
        return self._required("projectId")


Shape = Union[ShapeAttenuationObject, ShapeCalibration, ShapeDevice, ShapeMap, ShapeScale, ShapeWall, UnknownVariant]
