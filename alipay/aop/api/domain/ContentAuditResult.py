#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContentRiskInfo import ContentRiskInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContentAuditResult(AlipayModel):
    content_risk_info_list: Optional[List[ContentRiskInfo]] = None
    robot_check_finished: Optional[str] = None
    robot_status: Optional[str] = None
    rule_counts: Optional[str] = None
