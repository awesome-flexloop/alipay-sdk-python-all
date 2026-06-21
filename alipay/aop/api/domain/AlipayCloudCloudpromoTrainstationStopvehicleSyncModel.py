#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoTrainstationStopvehicleSyncModel(AlipayModel):
    car_image_url: Optional[str] = None
    car_number: Optional[str] = None
    departure_time: Optional[str] = None
    enter_time: Optional[str] = None
    floor: Optional[str] = None
    latitude: Optional[str] = None
    leave_parking_time: Optional[str] = None
    longitude: Optional[str] = None
    parking_lot_name: Optional[str] = None
    parking_number: Optional[str] = None
    place_name: Optional[str] = None
    poi_id: Optional[str] = None
    status: Optional[str] = None
    stop_time: Optional[str] = None
