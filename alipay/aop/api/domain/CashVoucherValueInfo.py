#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CashVoucherValueInfo(AlipayModel):
    threshold_amount: Optional[str] = None
    total_amount: Optional[str] = None
