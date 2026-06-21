#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LiveContentRiskInfo(AlipayModel):
    risk_infos: Optional[str] = None
    risk_level: Optional[str] = None
    risk_tips: Optional[str] = None
    rule_code: Optional[str] = None
    rule_name: Optional[str] = None
