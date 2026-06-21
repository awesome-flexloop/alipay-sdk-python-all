#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarRentalGoods(AlipayModel):
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    goods_num: Optional[str] = None
    goods_pic_url: Optional[str] = None
    goods_price: Optional[str] = None
    goods_specs: Optional[str] = None
