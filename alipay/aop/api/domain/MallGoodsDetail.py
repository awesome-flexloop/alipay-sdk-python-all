#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MallGoodsDetail(AlipayModel):
    body: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    org_price: Optional[str] = None
    price: Optional[str] = None
    quantity: Optional[str] = None
    show_url: Optional[str] = None
