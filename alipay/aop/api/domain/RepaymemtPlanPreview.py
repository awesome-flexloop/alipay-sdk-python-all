#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RepaymemtPlanPreview(AlipayModel):
    deduct_int_amt: Optional[str] = None
    end_date: Optional[str] = None
    initial_int_amt: Optional[str] = None
    repay_int_amt: Optional[str] = None
    repay_prin_amt: Optional[str] = None
    repay_total_amt: Optional[str] = None
    serv_amt: Optional[str] = None
    term_no: Optional[str] = None
