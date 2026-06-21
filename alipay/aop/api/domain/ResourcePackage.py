#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ResourcePackage(AlipayModel):
    currency: Optional[str] = None
    name: Optional[str] = None
    original_price: Optional[str] = None
    spec_code: Optional[str] = None
    time_unit: Optional[str] = None
    trade_price: Optional[str] = None
