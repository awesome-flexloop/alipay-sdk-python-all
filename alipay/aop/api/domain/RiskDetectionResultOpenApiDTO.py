#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RiskDetectionResultOnRiskPointOpenApiDTO import RiskDetectionResultOnRiskPointOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskDetectionResultOpenApiDTO(AlipayModel):
    document_no: Optional[str] = None
    document_type: Optional[str] = None
    need_break: Optional[str] = None
    risk_detection_result_on_risk_point_open_api_dtos: Optional[List[RiskDetectionResultOnRiskPointOpenApiDTO]] = None
    risk_level: Optional[str] = None
    second_level_business_link: Optional[str] = None
