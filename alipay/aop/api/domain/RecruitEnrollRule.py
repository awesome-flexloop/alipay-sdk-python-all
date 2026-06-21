#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecruitEnrollRuleData import RecruitEnrollRuleData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecruitEnrollRule(AlipayModel):
    max_size: Optional[str] = None
    min_size: Optional[str] = None
    required: Optional[str] = None
    rule_data: Optional[RecruitEnrollRuleData] = None
    type: Optional[str] = None
