#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BkPosGoodsInfo(AlipayModel):
    goods_name: Optional[str] = None
    goods_price: Optional[str] = None
