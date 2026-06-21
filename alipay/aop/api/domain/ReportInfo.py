#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReportInfo(AlipayModel):
    case_no: Optional[str] = None
    case_status: Optional[str] = None
    case_times: Optional[str] = None
    end_case_amount: Optional[str] = None
    end_case_date: Optional[str] = None
    indemnity_conclusion: Optional[str] = None
    pay_date: Optional[str] = None
    policy_no: Optional[str] = None
    product_name: Optional[str] = None
    report_date: Optional[str] = None
    report_no: Optional[str] = None
