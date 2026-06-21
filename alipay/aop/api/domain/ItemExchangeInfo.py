#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemExchangeInfo(AlipayModel):
    exchange_token: Optional[str] = None
    item_code: Optional[str] = None
    item_logo: Optional[str] = None
    item_name: Optional[str] = None
    point_amount: Optional[str] = None
    point_exchange_note: Optional[str] = None
    point_unit: Optional[str] = None
