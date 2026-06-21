#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RuleHitResult import RuleHitResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DialogueAuditResult(AlipayModel):
    request_id: Optional[str] = None
    rule_hit_results: Optional[List[RuleHitResult]] = None
