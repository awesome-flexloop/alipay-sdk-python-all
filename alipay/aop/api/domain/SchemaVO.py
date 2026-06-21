#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LoanTerm import LoanTerm
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SchemaVO(AlipayModel):
    daily_risk_int_rate: Optional[str] = None
    max_apply_amt: Optional[str] = None
    min_apply_amt: Optional[str] = None
    repay_mode_list: Optional[str] = None
    term_list: Optional[List[LoanTerm]] = None
