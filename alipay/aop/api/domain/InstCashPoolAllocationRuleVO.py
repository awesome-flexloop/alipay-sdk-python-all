#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InstAccountDTO import InstAccountDTO
from alipay.aop.api.domain.InstRuleCustomMemoVO import InstRuleCustomMemoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstCashPoolAllocationRuleVO(AlipayModel):
    inst_account: Optional[InstAccountDTO] = None
    inst_rule_custom_memo: Optional[InstRuleCustomMemoVO] = None
    limit_water_line: Optional[str] = None
    memo: Optional[str] = None
    need_custom_memo: Optional[str] = None
    operator: Optional[str] = None
    parent_inst_account: Optional[InstAccountDTO] = None
    rule_name: Optional[str] = None
    rule_order: Optional[str] = None
    rule_status: Optional[str] = None
    rule_type: Optional[str] = None
    target_water_line: Optional[str] = None
