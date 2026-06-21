#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitInfoDetail(AlipayModel):
    amount: Optional[str] = None
    benefit_type: Optional[str] = None
    count: Optional[str] = None
    description: Optional[str] = None
