#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EnterpriceSubsidyMsData import EnterpriceSubsidyMsData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnterpriceSubsidyData(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    fail_reason: Optional[str] = None
    mdtrt_id: Optional[str] = None
    ms_data: Optional[EnterpriceSubsidyMsData] = None
    name: Optional[str] = None
    offset_amount: Optional[str] = None
    order_id: Optional[str] = None
    pay_account: Optional[str] = None
    pay_account_type: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_fund_order_id: Optional[str] = None
    pay_time: Optional[str] = None
    setl_id: Optional[str] = None
    transfer_result: Optional[str] = None
