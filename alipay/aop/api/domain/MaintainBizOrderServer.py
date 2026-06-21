#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MaintainBizOrderServer(AlipayModel):
    order_server_id: Optional[str] = None
    origin_cost: Optional[str] = None
    out_product_id: Optional[str] = None
    real_cost: Optional[str] = None
    sale_num: Optional[str] = None
    service_category_id: Optional[str] = None
