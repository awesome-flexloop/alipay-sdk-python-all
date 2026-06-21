#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Position import Position
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StockQueryCondition(AlipayModel):
    end_date: Optional[str] = None
    position: Optional[List[Position]] = None
    start_date: Optional[str] = None
