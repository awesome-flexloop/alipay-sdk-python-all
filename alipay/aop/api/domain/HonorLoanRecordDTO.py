#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorLoanRecordDTO(AlipayModel):
    apply_date: Optional[str] = None
    apply_no: Optional[str] = None
    apply_time: Optional[str] = None
    loan_amount: Optional[str] = None
    out_order_no: Optional[str] = None
    status: Optional[str] = None
    total_term: Optional[str] = None
