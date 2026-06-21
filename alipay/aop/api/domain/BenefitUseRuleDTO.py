#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitUsageScopeDTO import BenefitUsageScopeDTO
from alipay.aop.api.domain.BenefitUseLimitDTO import BenefitUseLimitDTO
from alipay.aop.api.domain.BenefitValidPeriodDTO import BenefitValidPeriodDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitUseRuleDTO(AlipayModel):
    benefit_use_limit: Optional[BenefitUseLimitDTO] = None
    benefit_valid_period: Optional[BenefitValidPeriodDTO] = None
    usage_scope: Optional[BenefitUsageScopeDTO] = None
