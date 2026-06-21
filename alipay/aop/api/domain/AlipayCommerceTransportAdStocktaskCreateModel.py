#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.StockQueryCondition import StockQueryCondition
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportAdStocktaskCreateModel(AlipayModel):
    ad_user_id: Optional[str] = None
    charge_type: Optional[str] = None
    sell_mode: Optional[str] = None
    stock_query_condition: Optional[StockQueryCondition] = None
