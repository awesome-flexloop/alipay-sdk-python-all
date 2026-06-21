#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OilStationDetails(AlipayModel):
    address: Optional[str] = None
    discount_price: Optional[str] = None
    oil_station_name: Optional[str] = None
    oil_type: Optional[str] = None
    poi_id: Optional[str] = None
    sale_price: Optional[str] = None
    shop_id: Optional[str] = None
