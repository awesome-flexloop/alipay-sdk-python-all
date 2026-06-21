#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SellsInfo(AlipayModel):
    customer_sells: Optional[str] = None
    display_sells: Optional[str] = None
    real_sells: Optional[str] = None
    virtual_sells_range: Optional[str] = None
