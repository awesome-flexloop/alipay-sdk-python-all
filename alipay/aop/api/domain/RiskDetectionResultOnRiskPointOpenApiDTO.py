#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RiskDetectionResultOnRiskRulesMapDTO import RiskDetectionResultOnRiskRulesMapDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskDetectionResultOnRiskPointOpenApiDTO(AlipayModel):
    need_break: Optional[str] = None
    risk_detection_result_on_risk_rules_map_dto_list: Optional[List[RiskDetectionResultOnRiskRulesMapDTO]] = None
    risk_level: Optional[str] = None
    risk_point_code: Optional[str] = None
