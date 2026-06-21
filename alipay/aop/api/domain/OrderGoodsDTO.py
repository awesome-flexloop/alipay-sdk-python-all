#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderGoodsDTO(AlipayModel):
    goods_amount: Optional[str] = None
    goods_effective_duration: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    goods_prd_time: Optional[str] = None
    item_id: Optional[str] = None
