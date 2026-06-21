#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstallmentRepayPlan(AlipayModel):
    cur_term: Optional[str] = None
    paid_int_bal: Optional[str] = None
    paid_prin_bal: Optional[str] = None
    status: Optional[str] = None
    term_end_date: Optional[str] = None
    term_no: Optional[str] = None
    term_nom_int: Optional[str] = None
    term_nom_prin: Optional[str] = None
    term_ovd_int: Optional[str] = None
    term_ovd_int_pen_int: Optional[str] = None
    term_ovd_prin: Optional[str] = None
    term_ovd_prin_pen_int: Optional[str] = None
    term_start_date: Optional[str] = None
