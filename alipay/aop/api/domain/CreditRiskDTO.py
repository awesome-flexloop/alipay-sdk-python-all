#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditRiskDTO(AlipayModel):
    can_retry: Optional[str] = None
    data: Optional[str] = None
    risk_code: Optional[str] = None
