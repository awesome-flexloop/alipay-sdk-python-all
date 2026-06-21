#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Amount import Amount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitAmountInfo(AlipayModel):
    benefit_available_amount: Optional[Amount] = None
    benefit_total_amount: Optional[Amount] = None
