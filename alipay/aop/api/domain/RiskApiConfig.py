#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CategoryRiskInfoApiConfig import CategoryRiskInfoApiConfig
from alipay.aop.api.domain.QuotaGradientRuleApiConfig import QuotaGradientRuleApiConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskApiConfig(AlipayModel):
    category_risks: Optional[List[CategoryRiskInfoApiConfig]] = None
    deposit_type: Optional[str] = None
    evaluation_id: Optional[str] = None
    quota_gradient_rule: Optional[QuotaGradientRuleApiConfig] = None
