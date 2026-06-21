#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoBoardingpointInfoSyncModel(AlipayModel):
    boarding_point_name: Optional[str] = None
    comfort_level: Optional[str] = None
    floor: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    place_name: Optional[str] = None
    poi_id: Optional[str] = None
    vehicle_type: Optional[str] = None
    wait_people_number: Optional[str] = None
    wait_time: Optional[str] = None
