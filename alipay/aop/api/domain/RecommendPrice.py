#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecommendPrice(AlipayModel):
    freq: Optional[str] = None
    is_suggest_price: Optional[str] = None
    price: Optional[str] = None
