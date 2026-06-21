#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorRepayPlanTermDTO(AlipayModel):
    amount: Optional[str] = None
    overdue: Optional[str] = None
    overdue_amount: Optional[str] = None
    overdue_days: Optional[str] = None
    payable_term_amount: Optional[str] = None
    payable_term_inter_penalty: Optional[str] = None
    payable_term_interest: Optional[str] = None
    payable_term_penalty: Optional[str] = None
    payable_term_prin_penalty: Optional[str] = None
    payable_term_principal: Optional[str] = None
    should_repay_date: Optional[str] = None
    term_amount: Optional[str] = None
    term_inter_penalty: Optional[str] = None
    term_interest: Optional[str] = None
    term_no: Optional[str] = None
    term_penalty: Optional[str] = None
    term_prin_penalty: Optional[str] = None
    term_principal: Optional[str] = None
    term_status: Optional[str] = None
    term_total_discount: Optional[str] = None
