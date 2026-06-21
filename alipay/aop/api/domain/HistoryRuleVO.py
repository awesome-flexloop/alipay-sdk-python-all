#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HistoryRuleVO(AlipayModel):
    last_modified_time: Optional[str] = None
    module_code: Optional[str] = None
    outer_product_code: Optional[str] = None
    rule_conditions: Optional[str] = None
    rule_id: Optional[str] = None
