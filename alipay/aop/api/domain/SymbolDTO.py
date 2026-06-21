#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SymbolDTO(AlipayModel):
    code: Optional[str] = None
    currency: Optional[str] = None
    hand: Optional[str] = None
    hand_unit: Optional[str] = None
    list_type: Optional[str] = None
    market: Optional[str] = None
    name: Optional[str] = None
    price_decimal: Optional[str] = None
    sub_type: Optional[str] = None
    symbol: Optional[str] = None
    type: Optional[str] = None
