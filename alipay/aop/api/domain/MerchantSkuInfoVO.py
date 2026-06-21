#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantItemAttrVO import MerchantItemAttrVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantSkuInfoVO(AlipayModel):
    attrs: Optional[List[MerchantItemAttrVO]] = None
    original_price: Optional[str] = None
    out_sku_id: Optional[str] = None
    sale_price: Optional[str] = None
    sale_status: Optional[str] = None
    stock_num: Optional[str] = None
