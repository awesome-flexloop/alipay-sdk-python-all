#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemOrderVO(AlipayModel):
    ext_info: Optional[str] = None
    item_order_no: Optional[str] = None
    merchant_fund: Optional[str] = None
    platform_fund: Optional[str] = None
    price: Optional[str] = None
    quantity: Optional[str] = None
    sku_id: Optional[str] = None
    status: Optional[str] = None
