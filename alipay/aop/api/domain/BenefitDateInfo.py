#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitDateInfo(AlipayModel):
    benefit_active_time: Optional[str] = None
    benefit_expired_time: Optional[str] = None
    benefit_issue_time: Optional[str] = None
