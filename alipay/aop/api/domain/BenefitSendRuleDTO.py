#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BenefitBudgetDTO import BenefitBudgetDTO
from alipay.aop.api.domain.CollectLimitRuleDTO import CollectLimitRuleDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitSendRuleDTO(AlipayModel):
    budget: Optional[BenefitBudgetDTO] = None
    collect_limit_rules: Optional[List[CollectLimitRuleDTO]] = None
