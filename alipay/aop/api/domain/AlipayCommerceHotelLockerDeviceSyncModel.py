#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHotelLockerDeviceSyncModel(AlipayModel):
    alipay_org_id: Optional[str] = None
    building_id: Optional[str] = None
    building_name: Optional[str] = None
    building_no: Optional[str] = None
    device_id: Optional[str] = None
    device_isv_code: Optional[str] = None
    device_mac: Optional[str] = None
    device_name: Optional[str] = None
    device_p_code: Optional[str] = None
    device_sn: Optional[str] = None
    device_type: Optional[str] = None
    effective: Optional[str] = None
    floor: Optional[str] = None
    isv_org_id: Optional[str] = None
    open_type: Optional[str] = None
    operators_code: Optional[str] = None
    org_group_code: Optional[str] = None
    room_name: Optional[str] = None
    room_no: Optional[str] = None
    team_name: Optional[str] = None
