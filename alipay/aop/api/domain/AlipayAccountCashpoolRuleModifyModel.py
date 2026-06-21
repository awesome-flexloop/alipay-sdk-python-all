#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InstRuleCustomMemoVO import InstRuleCustomMemoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountCashpoolRuleModifyModel(AlipayModel):
    cash_pool_id: Optional[str] = None
    inst_rule_custom_memo: Optional[InstRuleCustomMemoVO] = None
    limit_walter_line: Optional[str] = None
    need_custom_memo: Optional[str] = None
    operator: Optional[str] = None
    rule_id: Optional[str] = None
    rule_status: Optional[str] = None
    rule_type: Optional[str] = None
    target_walter_line: Optional[str] = None
