#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RndBenefitRule(AlipayModel):
    max_benefit: Optional[str] = None
    min_benefit: Optional[str] = None
    proportion: Optional[str] = None
