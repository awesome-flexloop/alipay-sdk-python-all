#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.StuffStockInOrderItem import StuffStockInOrderItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StuffStockInOrder(AlipayModel):
    erp_order: Optional[str] = None
    erp_order_type: Optional[str] = None
    ext_info: Optional[str] = None
    order_items: Optional[List[StuffStockInOrderItem]] = None
    scheduled_receipt_date: Optional[str] = None
    warehouse_code: Optional[str] = None
