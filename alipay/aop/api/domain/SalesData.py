#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SalesData(AlipayModel):
    dt: Optional[str] = None
    order_count: Optional[str] = None
    refund_order_count: Optional[str] = None
    refund_sales_amount: Optional[str] = None
    sales_amount: Optional[str] = None
