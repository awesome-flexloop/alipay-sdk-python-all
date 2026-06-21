#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotmbsRoomBindModel(AlipayModel):
    dev_id: Optional[str] = None
    device_type: Optional[str] = None
    floor_num: Optional[str] = None
    hotel_id: Optional[str] = None
    hotel_name: Optional[str] = None
    project_id: Optional[str] = None
    room_no: Optional[str] = None
    sn: Optional[str] = None
