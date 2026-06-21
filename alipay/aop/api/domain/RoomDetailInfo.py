#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoomDetailInfo(AlipayModel):
    area: Optional[str] = None
    bed_desc: Optional[str] = None
    capacity: Optional[str] = None
    floor: Optional[str] = None
