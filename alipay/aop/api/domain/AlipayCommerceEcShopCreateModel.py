#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EcShop import EcShop
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcShopCreateModel(AlipayModel):
    operator_id: Optional[str] = None
    service_product_id: Optional[str] = None
    shop_info: Optional[EcShop] = None
