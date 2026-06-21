#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskRuleResultDTO(AlipayModel):
    risk_evaluation_detail: Optional[str] = None
    risk_event: Optional[str] = None
    risk_level: Optional[str] = None
    risk_note: Optional[str] = None
    risk_score: Optional[str] = None
    source_type: Optional[str] = None
