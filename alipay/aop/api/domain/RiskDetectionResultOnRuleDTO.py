#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RiskDetectionResultOnSubRuleDTO import RiskDetectionResultOnSubRuleDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskDetectionResultOnRuleDTO(AlipayModel):
    detection_model: Optional[str] = None
    need_break: Optional[str] = None
    risk_detection_result_on_sub_rule_dto_list: Optional[List[RiskDetectionResultOnSubRuleDTO]] = None
    risk_level: Optional[str] = None
    risk_point_code: Optional[str] = None
    risk_rule_id: Optional[str] = None
    risk_rule_name: Optional[str] = None
