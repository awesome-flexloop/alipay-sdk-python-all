#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GrouponRule import GrouponRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberRule(AlipayModel):
    appoint_date: Optional[str] = None
    auto_settlement_time: Optional[str] = None
    fix_date: Optional[str] = None
    freeze_amount: Optional[str] = None
    groupon_rule: Optional[GrouponRule] = None
    guarantee_amount: Optional[str] = None
    member_period: Optional[str] = None
    min_consumer_amount: Optional[str] = None
    min_consumer_times: Optional[str] = None
    original_amount: Optional[str] = None
    period_mode: Optional[str] = None
    promise_condition: Optional[str] = None
    promise_type: Optional[str] = None
    promise_type_desc: Optional[str] = None
    settlement_type: Optional[str] = None
    store_amount: Optional[str] = None
