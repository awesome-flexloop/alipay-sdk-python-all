#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CustomizeRuleResult import CustomizeRuleResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RcSmartCustomizeRuleResponse(AlipayModel):
    data: Optional[CustomizeRuleResult] = None
    message: Optional[str] = None
    result_code: Optional[str] = None
    success: Optional[str] = None
