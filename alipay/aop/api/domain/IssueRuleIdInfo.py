#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IssueRuleIdInfo(AlipayModel):
    issue_rule_id: Optional[str] = None
    outer_source_id: Optional[str] = None
