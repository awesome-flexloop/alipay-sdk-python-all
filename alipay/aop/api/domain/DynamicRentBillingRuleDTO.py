#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DynamicRentBillingRuleMultiStageDTO import DynamicRentBillingRuleMultiStageDTO
from alipay.aop.api.domain.DynamicRentBillingRuleSingleStageDTO import DynamicRentBillingRuleSingleStageDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DynamicRentBillingRuleDTO(AlipayModel):
    multi_stage: Optional[DynamicRentBillingRuleMultiStageDTO] = None
    single_stage: Optional[DynamicRentBillingRuleSingleStageDTO] = None
    type: Optional[str] = None
