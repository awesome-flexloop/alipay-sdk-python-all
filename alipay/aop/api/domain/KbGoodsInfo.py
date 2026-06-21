#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbGoodsInfo(AlipayModel):
    goods_category: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    price: Optional[str] = None
    quantity: Optional[str] = None
