#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderGoodsInfo(AlipayModel):
    goods_desc: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    goods_pic: Optional[str] = None
    goods_specs: Optional[str] = None
    quantity: Optional[str] = None
    unit_price: Optional[str] = None
