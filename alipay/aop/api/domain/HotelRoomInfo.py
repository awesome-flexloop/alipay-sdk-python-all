#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HotelGuests import HotelGuests
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HotelRoomInfo(AlipayModel):
    guests: Optional[List[HotelGuests]] = None
    room_number: Optional[str] = None
    room_type: Optional[str] = None
