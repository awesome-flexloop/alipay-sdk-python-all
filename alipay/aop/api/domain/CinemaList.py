#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ArrayList import ArrayList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CinemaList(AlipayModel):
    address: Optional[str] = None
    cinema_code: Optional[str] = None
    distance: Optional[str] = None
    id: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    lowest_price: Optional[str] = None
    market_price: Optional[str] = None
    near_future: Optional[List[ArrayList]] = None
