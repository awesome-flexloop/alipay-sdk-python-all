#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecommendGoods(AlipayModel):
    barcode: Optional[str] = None
    goods_code: Optional[str] = None
    rank: Optional[str] = None
    recommend_channels_count: Optional[str] = None
    recommend_goods_count: Optional[str] = None
    recommend_reason: Optional[str] = None
