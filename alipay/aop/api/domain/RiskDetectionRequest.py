#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.domain.RiskDetectionMap import RiskDetectionMap
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskDetectionRequest(AlipayModel):
    detection_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    detection_source: Optional[str] = None
    document_no: Optional[str] = None
    document_type: Optional[str] = None
    ext_info: Optional[List[RiskDetectionMap]] = None
    identity_id: Optional[str] = None
    risk_detection_parameters: Optional[List[RiskDetectionMap]] = None
    risk_point_codes: Optional[str] = None
    second_level_business_link: Optional[str] = None
    settle_ip_role_id: Optional[str] = None
