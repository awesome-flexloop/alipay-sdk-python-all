#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ControlRuleVO(AlipayModel):
    rule_key: Optional[str] = None
    rule_value: Optional[str] = None
