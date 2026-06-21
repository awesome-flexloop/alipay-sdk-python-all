#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodsInfoDetail(AlipayModel):
    goods_desc: Optional[str] = None
    goods_name: Optional[str] = None
    goods_type: Optional[str] = None
    price: Optional[str] = None
    quantity: Optional[str] = None
    unit: Optional[str] = None
