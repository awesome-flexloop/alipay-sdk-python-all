#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PreRepayPlanTermVO(AlipayModel):
    int_bal: Optional[str] = None
    prin_bal: Optional[str] = None
    repay_amt_total: Optional[str] = None
    term_end_date: Optional[str] = None
    term_no: Optional[str] = None
