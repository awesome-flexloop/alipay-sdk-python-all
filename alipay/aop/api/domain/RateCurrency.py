#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RateCurrency(AlipayModel):
    currency: Optional[str] = None
    currency_chinese_name: Optional[str] = None
    currency_icon: Optional[str] = None
