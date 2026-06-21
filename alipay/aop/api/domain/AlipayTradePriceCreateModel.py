#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ProductData import ProductData
from alipay.aop.api.domain.RecurringConfig import RecurringConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradePriceCreateModel(AlipayModel):
    metadata: Optional[str] = None
    product_data: Optional[ProductData] = None
    product_id: Optional[str] = None
    recurring: Optional[RecurringConfig] = None
    unit_amount: Optional[str] = None
