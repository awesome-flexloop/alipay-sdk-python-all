#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleMarketPriceCreateRequest import RecycleMarketPriceCreateRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleMarketpriceSyncModel(AlipayModel):
    market_price_list: Optional[List[RecycleMarketPriceCreateRequest]] = None
