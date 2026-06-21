#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReportBasicInfo(AlipayModel):
    accident_date: Optional[str] = None
    apply_trade_no: Optional[str] = None
    estimate_amount: Optional[str] = None
    policy_no: Optional[str] = None
    related_order_no: Optional[str] = None
    report_date: Optional[str] = None
    report_unique_key: Optional[str] = None
    reporter_contact_info: Optional[str] = None
    reporter_name: Optional[str] = None
    ticket_no: Optional[str] = None
