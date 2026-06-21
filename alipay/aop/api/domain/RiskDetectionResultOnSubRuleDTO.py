#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskDetectionResultOnSubRuleDTO(AlipayModel):
    detection_result_memo: Optional[str] = None
    need_break: Optional[str] = None
    risk_judge_sub_rule_id: Optional[str] = None
    risk_judge_sub_rule_name: Optional[str] = None
    risk_level: Optional[str] = None
    risk_rule_id: Optional[str] = None
    sub_rule_content: Optional[str] = None
    sub_rule_match_sucess: Optional[str] = None
