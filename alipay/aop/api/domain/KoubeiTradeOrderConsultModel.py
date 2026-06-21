#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodsInfo import GoodsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeOrderConsultModel(AlipayModel):
    apdid_token: Optional[str] = None
    goods_info: Optional[List[GoodsInfo]] = None
    request_id: Optional[str] = None
    shop_id: Optional[str] = None
    total_amount: Optional[str] = None
    undiscountable_amount: Optional[str] = None
    user_id: Optional[str] = None
