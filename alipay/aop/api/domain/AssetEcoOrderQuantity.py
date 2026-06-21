#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetEcoOrderQuantity(AlipayModel):
    eco_code: Optional[str] = None
    eco_name: Optional[str] = None
    eco_nfc_order_count: Optional[str] = None
    eco_order_count: Optional[str] = None
    sales_model: Optional[str] = None
    statistical_date: Optional[str] = None
