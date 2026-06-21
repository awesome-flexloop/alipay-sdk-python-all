#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArMonthlyBillDTO(AlipayModel):
    account_day: Optional[str] = None
    accrued_date: Optional[str] = None
    adjust_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    analysis_dmsn_1: Optional[str] = None
    analysis_dmsn_2: Optional[str] = None
    analysis_dmsn_3: Optional[str] = None
    analysis_dmsn_4: Optional[str] = None
    arrangement_no: Optional[str] = None
    bill_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    bill_end_date: Optional[str] = None
    bill_month: Optional[str] = None
    bill_no: Optional[str] = None
    bill_start_date: Optional[str] = None
    bill_type: Optional[str] = None
    charge_item_code: Optional[str] = None
    charge_type: Optional[str] = None
    check_status: Optional[str] = None
    checked_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    checking_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    clcn_basic_amt: Optional[str] = None
    clcn_basic_type: Optional[str] = None
    clcn_method: Optional[str] = None
    freeze_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    gmt_pay: Optional[str] = None
    inst_id: Optional[str] = None
    invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoiced_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    ip_id: Optional[str] = None
    ip_name: Optional[str] = None
    ip_role_id: Optional[str] = None
    last_moder: Optional[str] = None
    link_invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    pay_original: Optional[str] = None
    pay_status: Optional[str] = None
    pay_way: Optional[str] = None
    payee_account: Optional[str] = None
    payer_account: Optional[str] = None
    payer_ip_role_id: Optional[str] = None
    prod_code: Optional[str] = None
    received_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    record_id: Optional[str] = None
    service_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    settle_type: Optional[str] = None
    sign_ip_id: Optional[str] = None
    sign_ip_role_id: Optional[str] = None
    stl_ip_role_id: Optional[str] = None
    tax_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    tax_rate: Optional[str] = None
    tax_type: Optional[str] = None
    to_writeoff_detail_count: Optional[str] = None
    type: Optional[str] = None
    writeoff_detail_dount: Optional[str] = None
    writingoff_amt: Optional[MultiCurrencyMoneyOpenApi] = None
