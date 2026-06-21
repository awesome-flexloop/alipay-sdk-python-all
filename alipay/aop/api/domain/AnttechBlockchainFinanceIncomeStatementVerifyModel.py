#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceIncomeStatementVerifyModel(AlipayModel):
    biz_no: Optional[str] = None
    distribution_pro_no: Optional[str] = None
    distribution_rule_id: Optional[str] = None
    statement_no: Optional[str] = None
    trade_id: Optional[str] = None
    write_off_amount: Optional[str] = None
    write_off_time: Optional[str] = None
