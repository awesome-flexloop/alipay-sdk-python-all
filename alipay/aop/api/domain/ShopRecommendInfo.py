#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopRecommendInfo(AlipayModel):
    recommend: Optional[str] = None
    recommend_address: Optional[str] = None
    recommend_latitude: Optional[str] = None
    recommend_longtitude: Optional[str] = None
    recommend_name: Optional[str] = None
    unconfidence_reason: Optional[str] = None
