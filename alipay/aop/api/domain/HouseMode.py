#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HouseMode(AlipayModel):
    cook_num: Optional[str] = None
    desc: Optional[str] = None
    fee: Optional[str] = None
    floorage: Optional[str] = None
    hall_num: Optional[str] = None
    pic_url: Optional[str] = None
    room_num: Optional[str] = None
    toilet_num: Optional[str] = None
