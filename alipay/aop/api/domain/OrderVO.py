#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderVO(AlipayModel):
    apply_amount: Optional[str] = None
    apply_date: Optional[str] = None
    apply_no: Optional[str] = None
    ccy: Optional[str] = None
    effect_date: Optional[str] = None
    ext_info: Optional[str] = None
    repay_date: Optional[str] = None
    status: Optional[str] = None
