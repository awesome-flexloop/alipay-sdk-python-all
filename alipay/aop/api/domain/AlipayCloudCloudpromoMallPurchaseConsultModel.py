#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ProductVO import ProductVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMallPurchaseConsultModel(AlipayModel):
    address_detail: Optional[str] = None
    address_id: Optional[str] = None
    buyer: Optional[str] = None
    division_code: Optional[str] = None
    product_list: Optional[List[ProductVO]] = None
    receiver: Optional[str] = None
    receiver_phone: Optional[str] = None
    town_division_code: Optional[str] = None
