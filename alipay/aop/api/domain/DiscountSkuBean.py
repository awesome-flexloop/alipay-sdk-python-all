#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DiscountActivityBean import DiscountActivityBean
from alipay.aop.api.domain.InventoryBean import InventoryBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiscountSkuBean(AlipayModel):
    activity: Optional[DiscountActivityBean] = None
    inventory: Optional[InventoryBean] = None
    item_id: Optional[str] = None
    price: Optional[str] = None
    quantity: Optional[str] = None
    sku_id: Optional[str] = None
    spec_name: Optional[str] = None
    spec_value: Optional[str] = None
