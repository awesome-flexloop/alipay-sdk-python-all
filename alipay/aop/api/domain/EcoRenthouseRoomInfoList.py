#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcoRenthouseRoomInfoList(AlipayModel):
    deposit_end_time: Optional[str] = None
    ka_room_id: Optional[str] = None
    room_code: Optional[str] = None
    room_num: Optional[str] = None
