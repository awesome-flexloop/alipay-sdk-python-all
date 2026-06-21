#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantScreenHit(AlipayModel):
    input_type: Optional[str] = None
    risk_detail: Optional[str] = None
