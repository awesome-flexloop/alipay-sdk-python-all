#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpecInfo(AlipayModel):
    id: Optional[str] = None
    max_price: Optional[str] = None
    min_price: Optional[str] = None
    name: Optional[str] = None
    power_info: Optional[str] = None
    price: Optional[str] = None
