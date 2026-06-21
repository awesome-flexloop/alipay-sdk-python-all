#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RuleDefine(AlipayModel):
    biz_tids: Optional[str] = None
    entity_condition: Optional[str] = None
    entity_values: Optional[str] = None
