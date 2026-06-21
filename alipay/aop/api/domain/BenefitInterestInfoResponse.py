#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitInterestInfoResponse(AlipayModel):
    benefit_description: Optional[str] = None
    benefit_type: Optional[str] = None
    benefit_value: Optional[str] = None
