#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantPriceRelatedInfo(AlipayModel):
    back_product_code: Optional[str] = None
    price_rate: Optional[str] = None
