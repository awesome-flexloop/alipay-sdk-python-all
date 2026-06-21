#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CplifeRoomDetail(AlipayModel):
    address: Optional[str] = None
    building: Optional[str] = None
    group: Optional[str] = None
    out_room_id: Optional[str] = None
    room: Optional[str] = None
    room_id: Optional[str] = None
    unit: Optional[str] = None
