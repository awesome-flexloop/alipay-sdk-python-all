#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Product import Product
from alipay.aop.api.domain.Sale import Sale
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarFuellingProductModifyModel(AlipayModel):
    out_shop_id: Optional[str] = None
    product: Optional[List[Product]] = None
    sale: Optional[List[Sale]] = None
    shop_id: Optional[str] = None
