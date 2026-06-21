#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExRefRateInfoVO(AlipayModel):
    currency_pair: Optional[str] = None
    datum_currency: Optional[str] = None
    price_type: Optional[str] = None
    pub_date: Optional[str] = None
    pub_time: Optional[str] = None
    rate: Optional[str] = None
    target_currency: Optional[str] = None
