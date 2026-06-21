#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RepayDetailVO(AlipayModel):
    paid_int_amt: Optional[str] = None
    paid_ovd_int_amt: Optional[str] = None
    paid_ovd_int_penalty_amt: Optional[str] = None
    paid_ovd_prin_amt: Optional[str] = None
    paid_ovd_prin_penalty_amt: Optional[str] = None
    paid_prin_amt: Optional[str] = None
    repay_amt_total: Optional[str] = None
    repay_date: Optional[str] = None
