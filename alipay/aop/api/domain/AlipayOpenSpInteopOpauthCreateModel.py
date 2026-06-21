#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InteopOpAuthProductInfo import InteopOpAuthProductInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpInteopOpauthCreateModel(AlipayModel):
    inteop_order_no: Optional[str] = None
    inteop_product_info: Optional[List[InteopOpAuthProductInfo]] = None
