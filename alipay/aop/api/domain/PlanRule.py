#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PlanRule(AlipayModel):
    fixed_value: Optional[str] = None
    range_end_value: Optional[str] = None
    range_start_value: Optional[str] = None
    rule_desc: Optional[str] = None
    rule_name: Optional[str] = None
    rule_type: Optional[str] = None
