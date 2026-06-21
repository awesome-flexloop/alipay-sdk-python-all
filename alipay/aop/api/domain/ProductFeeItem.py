#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FeeItem import FeeItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductFeeItem(AlipayModel):
    fee_items: Optional[List[FeeItem]] = None
    product_name: Optional[str] = None
