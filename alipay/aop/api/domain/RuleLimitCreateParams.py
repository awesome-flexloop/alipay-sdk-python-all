#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RuleLimitContent import RuleLimitContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RuleLimitCreateParams(AlipayModel):
    limit_list: Optional[List[RuleLimitContent]] = None
    rule_type: Optional[str] = None
