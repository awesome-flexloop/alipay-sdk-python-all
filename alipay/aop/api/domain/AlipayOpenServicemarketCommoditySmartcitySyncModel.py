#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CommodityBaseInfo import CommodityBaseInfo
from alipay.aop.api.domain.SmartCityCommodityInfo import SmartCityCommodityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenServicemarketCommoditySmartcitySyncModel(AlipayModel):
    commodity_base_info: Optional[CommodityBaseInfo] = None
    commodity_id: Optional[str] = None
    is_pre: Optional[str] = None
    smart_city_commodity_info: Optional[SmartCityCommodityInfo] = None
    user_id: Optional[str] = None
