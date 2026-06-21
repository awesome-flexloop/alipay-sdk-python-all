#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustrySubFee(AlipayModel):
    charge_fee: Optional[str] = None
    original_charge_fee: Optional[str] = None
    switch_fee_rate: Optional[str] = None
