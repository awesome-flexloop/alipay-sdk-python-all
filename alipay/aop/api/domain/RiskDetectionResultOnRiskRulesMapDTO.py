#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RiskDetectionResultOnRuleDTO import RiskDetectionResultOnRuleDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskDetectionResultOnRiskRulesMapDTO(AlipayModel):
    group_key: Optional[str] = None
    risk_detection_result_on_rule_dto_list: Optional[List[RiskDetectionResultOnRuleDTO]] = None
