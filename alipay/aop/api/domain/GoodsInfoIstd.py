#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodsInfoIstd(AlipayModel):
    delivery_info: Optional[str] = None
    first_class: Optional[str] = None
    height: Optional[str] = None
    length: Optional[str] = None
    pickup_info: Optional[str] = None
    price: Optional[str] = None
    second_class: Optional[str] = None
    weight: Optional[str] = None
    width: Optional[str] = None
