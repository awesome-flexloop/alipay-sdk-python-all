#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KLineDTO(AlipayModel):
    amount: Optional[str] = None
    close_price: Optional[str] = None
    date: Optional[str] = None
    high_price: Optional[str] = None
    low_price: Optional[str] = None
    open_price: Optional[str] = None
    previous_price: Optional[str] = None
    volume: Optional[str] = None
