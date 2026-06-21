#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantItemAttrVO import MerchantItemAttrVO
from alipay.aop.api.domain.MerchantSkuInfoVO import MerchantSkuInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantItemInfoVO(AlipayModel):
    item_attrs: Optional[List[MerchantItemAttrVO]] = None
    out_item_id: Optional[str] = None
    skus: Optional[List[MerchantSkuInfoVO]] = None
