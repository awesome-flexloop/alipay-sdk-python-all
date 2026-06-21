#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitAccountFundPreAuthInfoDTO(AlipayModel):
    amount: Optional[str] = None
    budget_id: Optional[str] = None
    total_amount: Optional[str] = None
