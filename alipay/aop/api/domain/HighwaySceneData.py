#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HighwaySceneData(AlipayModel):
    car_type: Optional[str] = None
    end_province_code: Optional[str] = None
    end_station_code: Optional[str] = None
    end_station_id: Optional[str] = None
    end_station_latitude: Optional[str] = None
    end_station_longitude: Optional[str] = None
    end_station_name: Optional[str] = None
    end_station_province: Optional[str] = None
    end_time: Optional[str] = None
    lane_no: Optional[str] = None
    out_trip_id: Optional[str] = None
    start_province_code: Optional[str] = None
    start_station_code: Optional[str] = None
    start_station_id: Optional[str] = None
    start_station_latitude: Optional[str] = None
    start_station_longitude: Optional[str] = None
    start_station_name: Optional[str] = None
    start_station_province: Optional[str] = None
    start_time: Optional[str] = None
    sub_scene: Optional[str] = None
    sub_scene_desc: Optional[str] = None
    sub_type: Optional[str] = None
