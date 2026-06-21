#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApplyGoodsInfo(AlipayModel):
    alipay_goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    remark: Optional[str] = None
    show_url_1: Optional[str] = None
    show_url_2: Optional[str] = None
    show_url_3: Optional[str] = None
    three_dimension: Optional[str] = None
    weight: Optional[str] = None
