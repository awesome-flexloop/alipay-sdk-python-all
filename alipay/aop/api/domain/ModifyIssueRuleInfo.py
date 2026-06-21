#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ModifyIssueRuleInfo(AlipayModel):
    effective_period: Optional[str] = None
    invalid_mode: Optional[str] = None
    invalid_mode_value: Optional[str] = None
    issue_amount_value: Optional[str] = None
    issue_rule_id: Optional[str] = None
    issue_rule_name: Optional[str] = None
    issue_type: Optional[str] = None
    quota_type: Optional[str] = None
    share_mode: Optional[str] = None
