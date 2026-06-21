#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.QueryRange import QueryRange
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEngineeringInfrastructureStockKlineQueryModel(AlipayModel):
    count: Optional[str] = None
    period: Optional[str] = None
    query_range: Optional[QueryRange] = None
    split: Optional[str] = None
    symbol: Optional[str] = None
