#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityBenefit(AlipayModel):
    benefit_rule: Optional[str] = None
    out_benefit_id: Optional[str] = None
    priority: Optional[str] = None
    status: Optional[str] = None
