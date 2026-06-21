#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HelloBikePriceCondition(AlipayModel):
    card_type_left: Optional[str] = None
    card_type_right: Optional[str] = None
    coefficient_left: Optional[str] = None
    coefficient_right: Optional[str] = None
