#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcOrderLineResult(AlipayModel):
    logistics_status: Optional[str] = None
    number: Optional[str] = None
    order_id: Optional[str] = None
    order_line_id: Optional[str] = None
    order_line_status: Optional[str] = None
    pay_fee: Optional[str] = None
    product_id: Optional[str] = None
    product_pic: Optional[str] = None
    product_title: Optional[str] = None
    sku_id: Optional[str] = None
    sku_title: Optional[str] = None
