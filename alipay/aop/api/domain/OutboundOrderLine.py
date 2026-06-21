#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OutboundOrderLine(AlipayModel):
    batch_code: Optional[str] = None
    expire_date: Optional[str] = None
    goods_code: Optional[str] = None
    inventory_type: Optional[str] = None
    plan_quantity: Optional[str] = None
    price: Optional[str] = None
    product_date: Optional[str] = None
    remark: Optional[str] = None
