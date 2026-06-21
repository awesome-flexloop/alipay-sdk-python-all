#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayChargePricingVO(AlipayModel):
    actual_charge: Optional[str] = None
    actual_charge_rate: Optional[str] = None
    charge_code: Optional[str] = None
    charge_name: Optional[str] = None
    origin_charge: Optional[str] = None
    origin_charge_rate: Optional[str] = None
