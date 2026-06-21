#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FeeValue(AlipayModel):
    bottom_cent: Optional[str] = None
    currency_code: Optional[str] = None
    fix_cent: Optional[str] = None
    lower: Optional[str] = None
    rate_unit: Optional[str] = None
    rate_value: Optional[str] = None
    top_cent: Optional[str] = None
    upper: Optional[str] = None
