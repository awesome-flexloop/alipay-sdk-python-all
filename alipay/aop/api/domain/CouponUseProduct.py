#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CouponUseProduct(AlipayModel):
    commodity_code: Optional[str] = None
    spec_code: Optional[str] = None
