#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstRepayPlan(AlipayModel):
    cur_term: Optional[str] = None
    cur_term_interest: Optional[str] = None
    cur_term_interest_penalty: Optional[str] = None
    cur_term_principal: Optional[str] = None
    cur_term_principal_penalty: Optional[str] = None
    repaid_interest: Optional[str] = None
    repaid_interest_penalty: Optional[str] = None
    repaid_principal: Optional[str] = None
    repaid_principal_penalty: Optional[str] = None
    status: Optional[str] = None
    term_end_date: Optional[str] = None
    term_no: Optional[str] = None
    term_start_date: Optional[str] = None
