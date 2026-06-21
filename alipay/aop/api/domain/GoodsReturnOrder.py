#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodsReturnOrderItem import GoodsReturnOrderItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodsReturnOrder(AlipayModel):
    erp_order: Optional[str] = None
    erp_order_type: Optional[str] = None
    ext_info: Optional[str] = None
    memo: Optional[str] = None
    order_item: Optional[List[GoodsReturnOrderItem]] = None
    ori_erp_order: Optional[str] = None
    ori_erp_order_type: Optional[str] = None
