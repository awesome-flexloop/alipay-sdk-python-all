#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FeeItemPrice(AlipayModel):
    amount: Optional[str] = None
    cloud_product_code: Optional[str] = None
    cloud_product_name: Optional[str] = None
    fee_item_code: Optional[str] = None
    fee_item_name: Optional[str] = None
    measuring_unit_code: Optional[str] = None
    measuring_unit_name: Optional[str] = None
