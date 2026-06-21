#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeductionOrderOnceInfo(AlipayModel):
    certificate_serial: Optional[str] = None
    deduction_amount: Optional[str] = None
    deduction_cash: Optional[str] = None
    period: Optional[str] = None
