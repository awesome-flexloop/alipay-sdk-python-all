#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ProductOrderDTO import ProductOrderDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HbProductOrderQueryResponse(AlipayModel):
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    product_order_list: Optional[List[ProductOrderDTO]] = None
    success: Optional[str] = None
