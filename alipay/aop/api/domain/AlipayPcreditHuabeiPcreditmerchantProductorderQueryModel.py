#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ProductOrderQueryItem import ProductOrderQueryItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiPcreditmerchantProductorderQueryModel(AlipayModel):
    biz_from: Optional[str] = None
    from_app: Optional[str] = None
    pid: Optional[str] = None
    product_order_query_items: Optional[List[ProductOrderQueryItem]] = None
