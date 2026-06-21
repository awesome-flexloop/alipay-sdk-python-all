#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ValidationRule(AlipayModel):
    cons_type: Optional[str] = None
    error_msg: Optional[str] = None
    min_amount: Optional[str] = None
    rule_text: Optional[str] = None
    rule_type: Optional[str] = None
