#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RiskRuleResultDTO import RiskRuleResultDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskEvaluationResult(AlipayModel):
    risk_instance_id: Optional[str] = None
    risk_level: Optional[str] = None
    risk_rule_result_list: Optional[List[RiskRuleResultDTO]] = None
