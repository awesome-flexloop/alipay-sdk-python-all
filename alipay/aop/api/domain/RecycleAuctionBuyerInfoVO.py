#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleAuctionBuyerInfoVO(AlipayModel):
    address: Optional[str] = None
    buyer_identify: Optional[str] = None
    buyer_mobile: Optional[str] = None
    buyer_name: Optional[str] = None
    city: Optional[str] = None
    city_code: Optional[str] = None
    distinct: Optional[str] = None
    district_code: Optional[str] = None
    province: Optional[str] = None
    province_code: Optional[str] = None
