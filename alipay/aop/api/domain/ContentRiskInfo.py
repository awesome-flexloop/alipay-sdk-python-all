#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RiskInfo import RiskInfo
from alipay.aop.api.domain.SubContentRiskInfo import SubContentRiskInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContentRiskInfo(AlipayModel):
    content_file_type: Optional[str] = None
    ext: Optional[str] = None
    ocr_info: Optional[str] = None
    out_content_id: Optional[str] = None
    risk_info_list: Optional[List[RiskInfo]] = None
    sub_content_risk_info_list: Optional[List[SubContentRiskInfo]] = None
