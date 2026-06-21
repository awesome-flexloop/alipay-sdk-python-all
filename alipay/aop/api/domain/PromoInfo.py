#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoInfo(AlipayModel):
    ceiling_amount: Optional[str] = None
    reduction_amount: Optional[str] = None
    reduction_ratio: Optional[str] = None
    specified_amount: Optional[str] = None
