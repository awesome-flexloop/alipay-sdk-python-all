#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SummaryBillOpenApiDTO(AlipayModel):
    adjust_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    bill_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    bill_month: Optional[str] = None
    bill_no: Optional[str] = None
    bill_status: Optional[str] = None
    biz_pd_code: Optional[str] = None
    fund_settle_time: Optional[str] = None
    inst_id: Optional[str] = None
    payee_ip_role_id: Optional[str] = None
    real_bill_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    settle_ip_role_id: Optional[str] = None
    settle_status: Optional[str] = None
    settle_time_type: Optional[str] = None
    settled_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    source: Optional[str] = None
