#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HealthServiceSku import HealthServiceSku
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HealthServiceItem(AlipayModel):
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    merchant_item_bar_code: Optional[str] = None
    merchant_item_code: Optional[str] = None
    price: Optional[str] = None
    sku_list: Optional[HealthServiceSku] = None
    skus: Optional[List[HealthServiceSku]] = None
