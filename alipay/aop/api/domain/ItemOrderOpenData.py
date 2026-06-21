#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemOrderOpenData(AlipayModel):
    ext_info: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_order_id: Optional[str] = None
    order_id: Optional[str] = None
    quantity: Optional[str] = None
    real_amount: Optional[str] = None
    sku_id: Optional[str] = None
    snapshot_id: Optional[str] = None
    status: Optional[str] = None
    subsidy_amount: Optional[str] = None
    unit_price: Optional[str] = None
