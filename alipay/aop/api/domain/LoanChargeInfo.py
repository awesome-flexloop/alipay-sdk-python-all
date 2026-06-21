#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InstallmentValue import InstallmentValue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LoanChargeInfo(AlipayModel):
    charge_code: Optional[str] = None
    charge_name: Optional[str] = None
    instal_chrg_rate: Optional[InstallmentValue] = None
