#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VenueProductSimpleInfo(AlipayModel):
    category_name: Optional[str] = None
    count: Optional[str] = None
    end_time: Optional[str] = None
    order_product_id: Optional[str] = None
    product_name: Optional[str] = None
    product_type: Optional[str] = None
    sale_amount: Optional[str] = None
    start_time: Optional[str] = None
    zone_name: Optional[str] = None
