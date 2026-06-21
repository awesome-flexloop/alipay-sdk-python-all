#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AirticketPriceQueryInfo(AlipayModel):
    arr_city_code: Optional[str] = None
    dep_city_code: Optional[str] = None
    dep_date: Optional[str] = None
    flight_no: Optional[str] = None
    has_lowest: Optional[str] = None
    has_transfer: Optional[str] = None
    lowest_price: Optional[str] = None
    transit_city_code: Optional[str] = None
