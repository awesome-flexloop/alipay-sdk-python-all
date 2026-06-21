#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LifeServiceRoomInfo(AlipayModel):
    book_end_time: Optional[str] = None
    book_start_time: Optional[str] = None
    room_id: Optional[str] = None
    room_name: Optional[str] = None
