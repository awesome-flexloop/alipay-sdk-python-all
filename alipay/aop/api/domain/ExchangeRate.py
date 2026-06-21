#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExchangeRate(AlipayModel):
    base_currency: Optional[str] = None
    exchange_currency: Optional[str] = None
    rate: Optional[str] = None
