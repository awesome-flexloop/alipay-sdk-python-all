#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HotelRoomVO(AlipayModel):
    build: Optional[str] = None
    feature_tag_list: Optional[str] = None
    floor: Optional[str] = None
    room_area: Optional[str] = None
    room_no: Optional[str] = None
