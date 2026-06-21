#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConditionItemPattern(AlipayModel):
    logical_operator: Optional[str] = None
    operation_value: Optional[str] = None
    operator_rule: Optional[str] = None
    period: Optional[str] = None
    rule_unit: Optional[str] = None
