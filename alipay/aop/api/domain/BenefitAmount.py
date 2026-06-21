#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitAmount(AlipayModel):
    benefit_desc: Optional[str] = None
    benefit_money: Optional[str] = None
    type: Optional[str] = None
