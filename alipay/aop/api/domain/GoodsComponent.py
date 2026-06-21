#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodsComponent(AlipayModel):
    goods_code: Optional[str] = None
    goods_name: Optional[str] = None
    quantity: Optional[str] = None
