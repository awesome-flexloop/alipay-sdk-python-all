#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LogicalRuleItemDTO import LogicalRuleItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LogicalRuleGroupDTO(AlipayModel):
    logical_rules: Optional[List[LogicalRuleItemDTO]] = None
