#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RiskInfoDetail import RiskInfoDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskInfo(AlipayModel):
    biz_rule: Optional[str] = None
    notice: Optional[str] = None
    risk_info_detail_list: Optional[List[RiskInfoDetail]] = None
    risk_level: Optional[str] = None
    rule_code: Optional[str] = None
    rule_name: Optional[str] = None
    rule_robot_status: Optional[str] = None
