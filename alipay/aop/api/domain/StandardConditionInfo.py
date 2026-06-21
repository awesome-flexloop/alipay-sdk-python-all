#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StandardConditionInfo(AlipayModel):
    rule_factor: Optional[str] = None
    rule_id: Optional[str] = None
    rule_name: Optional[str] = None
    rule_operator: Optional[str] = None
    rule_value: Optional[str] = None
