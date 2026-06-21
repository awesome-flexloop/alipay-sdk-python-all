#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RefundRuleDetail import RefundRuleDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundRule(AlipayModel):
    end_date: Optional[str] = None
    refund_rule_details: Optional[List[RefundRuleDetail]] = None
    refund_rule_id: Optional[str] = None
    refund_rule_type: Optional[str] = None
    start_date: Optional[str] = None
