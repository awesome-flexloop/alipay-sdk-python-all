#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RuleMarkInfo(AlipayModel):
    comment: Optional[str] = None
    mark_result: Optional[str] = None
    rule_code: Optional[str] = None
    status: Optional[str] = None
