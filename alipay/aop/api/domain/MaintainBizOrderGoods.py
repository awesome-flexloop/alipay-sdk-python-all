#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MaintainBizOrderGoods(AlipayModel):
    goods_image: Optional[str] = None
    order_goods_id: Optional[str] = None
    original_cost: Optional[str] = None
    out_goods_no: Optional[str] = None
    out_package_id: Optional[str] = None
    package_name: Optional[str] = None
    real_cost: Optional[str] = None
    sale_num: Optional[str] = None
