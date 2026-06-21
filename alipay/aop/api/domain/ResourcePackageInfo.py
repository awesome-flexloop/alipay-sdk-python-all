#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ProductFeeItem import ProductFeeItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ResourcePackageInfo(AlipayModel):
    can_alter: Optional[str] = None
    error_msg: Optional[str] = None
    original_unit_amount: Optional[str] = None
    product_fee_items: Optional[List[ProductFeeItem]] = None
    spec_code: Optional[str] = None
    spec_desc: Optional[str] = None
    spec_name: Optional[str] = None
    trade_unit_amount: Optional[str] = None
