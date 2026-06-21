#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MaitainShopProduct import MaitainShopProduct
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarMaintainServiceproductUpdateModel(AlipayModel):
    operation_type: Optional[str] = None
    out_product_id: Optional[str] = None
    shop_product: Optional[MaitainShopProduct] = None
