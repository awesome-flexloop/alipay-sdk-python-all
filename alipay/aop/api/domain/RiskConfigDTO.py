#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CategoryRiskDTO import CategoryRiskDTO
from alipay.aop.api.domain.QuotaGradientRuleDTO import QuotaGradientRuleDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskConfigDTO(AlipayModel):
    category_risks: Optional[List[CategoryRiskDTO]] = None
    quota_gradient_rule: Optional[QuotaGradientRuleDTO] = None
