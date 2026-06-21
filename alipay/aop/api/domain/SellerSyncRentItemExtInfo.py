#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SellerSyncRentItemExtInfo(AlipayModel):
    after_coupon_price: Optional[str] = None
    item_brand: Optional[str] = None
    item_category: Optional[str] = None
    item_color: Optional[str] = None
    item_model: Optional[str] = None
    item_name: Optional[str] = None
    item_ram: Optional[str] = None
    item_state: Optional[str] = None
    official_price: Optional[str] = None
    provider_name: Optional[str] = None
    purchasing_price: Optional[str] = None
    serial_no: Optional[str] = None
