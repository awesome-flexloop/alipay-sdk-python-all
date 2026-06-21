#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpStockInfoClasses(AlipayModel):
    board_type: Optional[str] = None
    code: Optional[str] = None
    market_date: Optional[str] = None
    short_name: Optional[str] = None
