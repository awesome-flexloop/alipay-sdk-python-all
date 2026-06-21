#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotmbsIsvdeviceBindModel(AlipayModel):
    bt_mac: Optional[str] = None
    device_category: Optional[str] = None
    device_category_code: Optional[str] = None
    device_solution: Optional[str] = None
    floor_num: Optional[str] = None
    project_id: Optional[str] = None
    room_num: Optional[str] = None
    scene_category_code: Optional[str] = None
    scene_type: Optional[str] = None
    sn: Optional[str] = None
