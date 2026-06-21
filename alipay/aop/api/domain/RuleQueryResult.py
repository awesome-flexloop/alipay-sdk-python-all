#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RuleInfo import RuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RuleQueryResult(AlipayModel):
    rule_info_list: Optional[List[RuleInfo]] = None
