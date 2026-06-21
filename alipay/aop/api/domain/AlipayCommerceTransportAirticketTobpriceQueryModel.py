#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportAirticketTobpriceQueryModel(AlipayModel):
    arr_city_code: Optional[str] = None
    dep_city_code: Optional[str] = None
    dep_date: Optional[str] = None
    out_biz_no: Optional[str] = None
