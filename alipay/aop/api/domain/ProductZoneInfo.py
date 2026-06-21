#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductZoneInfo(AlipayModel):
    end_time: Optional[str] = None
    origin_price: Optional[str] = None
    out_zone_id: Optional[str] = None
    sale_price: Optional[str] = None
    start_time: Optional[str] = None
    stock_count: Optional[str] = None
    zone_name: Optional[str] = None
