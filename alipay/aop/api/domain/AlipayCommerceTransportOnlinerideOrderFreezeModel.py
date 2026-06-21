#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VehicleLocationInfo import VehicleLocationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportOnlinerideOrderFreezeModel(AlipayModel):
    docking_circle: Optional[str] = None
    estimated_pickup_time: Optional[str] = None
    exist_driver: Optional[str] = None
    order_no: Optional[str] = None
    pick_up_route_id: Optional[str] = None
    schedule_id: Optional[str] = None
    upgrade_status: Optional[str] = None
    vehicle_distance: Optional[str] = None
    vehicle_info: Optional[VehicleLocationInfo] = None
