#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SimpleMockModel(AlipayModel):
    count_items: Optional[str] = None
    happen_time: Optional[str] = None
    price_num: Optional[str] = None
    right: Optional[str] = None
    trade_no: Optional[str] = None
