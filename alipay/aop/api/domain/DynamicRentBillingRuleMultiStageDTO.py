#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MultiStageAmountConfigDTO import MultiStageAmountConfigDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DynamicRentBillingRuleMultiStageDTO(AlipayModel):
    billing_cap: Optional[str] = None
    stage_amount_config_list: Optional[List[MultiStageAmountConfigDTO]] = None
