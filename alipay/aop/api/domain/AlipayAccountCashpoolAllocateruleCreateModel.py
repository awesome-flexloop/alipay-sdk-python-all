#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InstCashPoolAllocationRuleVO import InstCashPoolAllocationRuleVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountCashpoolAllocateruleCreateModel(AlipayModel):
    allocation_rule: Optional[InstCashPoolAllocationRuleVO] = None
    cash_pool_id: Optional[str] = None
    operator: Optional[str] = None
    rule_group_id: Optional[str] = None
