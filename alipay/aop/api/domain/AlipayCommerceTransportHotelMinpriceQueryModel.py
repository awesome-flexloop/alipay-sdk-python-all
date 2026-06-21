#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportHotelMinpriceQueryModel(AlipayModel):
    arrival_date: Optional[str] = None
    departure_date: Optional[str] = None
    hotel_id: Optional[str] = None
    open_id: Optional[str] = None
    options: Optional[str] = None
    room_id: Optional[str] = None
    user_id: Optional[str] = None
