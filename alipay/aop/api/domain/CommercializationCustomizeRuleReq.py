#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommercializationCustomizeRuleReq(AlipayModel):
    attention_level: Optional[str] = None
    black_list: Optional[str] = None
    request_id: Optional[str] = None
    required_list: Optional[str] = None
    risk_level: Optional[str] = None
    risk_tips: Optional[str] = None
    rule_code: Optional[str] = None
    rule_desc: Optional[str] = None
    rule_name: Optional[str] = None
    scene_code: Optional[str] = None
    white_list: Optional[str] = None
