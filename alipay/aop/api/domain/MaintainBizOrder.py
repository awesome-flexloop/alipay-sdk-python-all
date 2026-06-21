#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MaintainBizOrder(AlipayModel):
    origin_cost: Optional[str] = None
    out_product_id: Optional[str] = None
    real_cost: Optional[str] = None
    sale_num: Optional[str] = None
    service_category_id: Optional[str] = None
