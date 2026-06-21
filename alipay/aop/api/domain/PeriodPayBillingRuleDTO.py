#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PeriodPayBillingRuleDynamicDTO import PeriodPayBillingRuleDynamicDTO
from alipay.aop.api.domain.PeriodPayBillingRuleFixedDTO import PeriodPayBillingRuleFixedDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PeriodPayBillingRuleDTO(AlipayModel):
    dynamic: Optional[PeriodPayBillingRuleDynamicDTO] = None
    fixed: Optional[PeriodPayBillingRuleFixedDTO] = None
    type: Optional[str] = None
