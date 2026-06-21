#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryJobPayslipSyncModel(AlipayModel):
    amount: Optional[str] = None
    bank_code: Optional[str] = None
    bill_detail_url: Optional[str] = None
    card_no: Optional[str] = None
    channel: Optional[str] = None
    company_cert_no: Optional[str] = None
    company_name: Optional[str] = None
    contact_info: Optional[str] = None
    login_id: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    remark: Optional[str] = None
    salary_time: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
