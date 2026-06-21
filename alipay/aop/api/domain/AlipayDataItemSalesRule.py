#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataItemSalesRule(AlipayModel):
    buyer_crowd_limit: Optional[str] = None
    daily_sales_limit: Optional[str] = None
    user_sales_limit: Optional[str] = None
