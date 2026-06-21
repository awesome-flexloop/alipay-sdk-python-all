#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankPaymentTradeBankBranchQueryModel(AlipayModel):
    bank_name: Optional[str] = None
    branch_bank_code: Optional[str] = None
    district_code: Optional[str] = None
    root_bank_code: Optional[str] = None
