#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApMonthlyBillCustOpenApiResponse(AlipayModel):
    analysis_dmsn_1: Optional[str] = None
    analysis_dmsn_2: Optional[str] = None
    analysis_dmsn_3: Optional[str] = None
    analysis_dmsn_4: Optional[str] = None
    ar_no: Optional[str] = None
    auth_invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    bill_invoice_link_status: Optional[str] = None
    bill_month: Optional[str] = None
    bill_no: Optional[str] = None
    biz_type: Optional[str] = None
    end_date: Optional[str] = None
    fbd_pay_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    fbd_pay_type: Optional[str] = None
    inst_id: Optional[str] = None
    invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    ip_role_id: Optional[str] = None
    ip_role_name: Optional[str] = None
    mid: Optional[str] = None
    new_can_invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    paid_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    pay_channel: Optional[str] = None
    pay_status: Optional[str] = None
    pd_code: Optional[str] = None
    pd_name: Optional[str] = None
    price_id: Optional[str] = None
    price_name: Optional[str] = None
    price_policy_id: Optional[str] = None
    price_policy_name: Optional[str] = None
    real_bill_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    settle_type: Optional[str] = None
    start_date: Optional[str] = None
    tax_amt: Optional[MultiCurrencyMoneyOpenApi] = None
