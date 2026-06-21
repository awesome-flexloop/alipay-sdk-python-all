#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemOrderInfoDTO(AlipayModel):
    barcode: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    quantity: Optional[str] = None
    quantity_dec: Optional[str] = None
    sku_id: Optional[str] = None
    sku_total_price: Optional[str] = None
    unit_price: Optional[str] = None
