#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IssueRuleInfo(AlipayModel):
    effective_period: Optional[str] = None
    invalid_mode: Optional[str] = None
    invalid_mode_value: Optional[str] = None
    issue_amount_value: Optional[str] = None
    issue_end_date: Optional[str] = None
    issue_rule_id: Optional[str] = None
    issue_rule_name: Optional[str] = None
    issue_start_date: Optional[str] = None
    issue_type: Optional[str] = None
    outer_source_id: Optional[str] = None
    quota_type: Optional[str] = None
    share_mode: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
