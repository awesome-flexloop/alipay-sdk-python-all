#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceDeviceinstanceCreateormodifyModel(AlipayModel):
    address: Optional[str] = None
    biz_token: Optional[str] = None
    building_name: Optional[str] = None
    city_name: Optional[str] = None
    device_instance_ext_info: Optional[str] = None
    device_instance_id: Optional[str] = None
    device_instance_pos_name: Optional[str] = None
    district: Optional[str] = None
    height: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    province_name: Optional[str] = None
    screen_size: Optional[str] = None
    status: Optional[str] = None
    width: Optional[str] = None
