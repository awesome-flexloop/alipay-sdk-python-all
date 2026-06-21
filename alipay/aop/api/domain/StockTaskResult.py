#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.StockQuantity import StockQuantity
from alipay.aop.api.domain.StockQueryCondition import StockQueryCondition
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StockTaskResult(AlipayModel):
    charge_type: Optional[str] = None
    query_time: Optional[str] = None
    sell_mode: Optional[str] = None
    stock_quantity: Optional[List[StockQuantity]] = None
    stock_query_condition: Optional[StockQueryCondition] = None
    task_id: Optional[str] = None
    unit_price: Optional[str] = None
