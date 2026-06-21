#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CategoryRiskInfo import CategoryRiskInfo
from alipay.aop.api.domain.QuotaGradientRule import QuotaGradientRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskConfig(AlipayModel):
    category_risks: Optional[List[CategoryRiskInfo]] = None
    quota_gradient_rule: Optional[QuotaGradientRule] = None
