#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtInfoPair import ExtInfoPair
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemPromoInfoSyncRequest(AlipayModel):
    promo_ext_info: Optional[List[ExtInfoPair]] = None
    promo_price: Optional[str] = None
    promo_stock_total: Optional[str] = None
    promo_type: Optional[str] = None
    valid_time_end: Optional[str] = None
    valid_time_start: Optional[str] = None
