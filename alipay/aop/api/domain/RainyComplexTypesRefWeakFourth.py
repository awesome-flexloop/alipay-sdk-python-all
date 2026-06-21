#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RainyComplexTypesRefWeakFourth(AlipayModel):
    seconde_demo_boolean: Optional[str] = None
    seconde_demo_date: Optional[str] = None
    seconde_demo_num: Optional[str] = None
    seconde_demo_price: Optional[str] = None
    seconde_demo_string: Optional[str] = None
