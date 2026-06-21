#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PortfolioDetailProductInfo(AlipayModel):
    asset_category: Optional[str] = None
    product_abbr_name: Optional[str] = None
    product_code: Optional[str] = None
    product_id: Optional[str] = None
    product_proportion: Optional[str] = None
    product_type: Optional[str] = None
