#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ShopScoreResultInfo import ShopScoreResultInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopDataDetail(AlipayModel):
    city_name: Optional[str] = None
    county_name: Optional[str] = None
    poi_id: Optional[str] = None
    province_name: Optional[str] = None
    shop_address: Optional[str] = None
    shop_name: Optional[str] = None
    shop_score_result: Optional[ShopScoreResultInfo] = None
