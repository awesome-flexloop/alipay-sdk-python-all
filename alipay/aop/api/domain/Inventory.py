#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Inventory(AlipayModel):
    batch_code: Optional[str] = None
    expire_date: Optional[str] = None
    extend_props: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    goods_code: Optional[str] = None
    inventory_type: Optional[str] = None
    lock_quantity: Optional[str] = None
    product_date: Optional[str] = None
    quantity: Optional[str] = None
    real_quantity: Optional[str] = None
    warehouse_code: Optional[str] = None
