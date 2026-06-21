#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RoomDetailInfo import RoomDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoomInfo(AlipayModel):
    room_detail: Optional[RoomDetailInfo] = None
    room_id: Optional[str] = None
    room_name: Optional[str] = None
