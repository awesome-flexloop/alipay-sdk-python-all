#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizFundReportResult(AlipayModel):
    alipay_amount: Optional[str] = None
    batch_type: Optional[str] = None
    biz_type: Optional[str] = None
    biz_type_desc: Optional[str] = None
    charge_fee: Optional[str] = None
    gmt_create: Optional[str] = None
    instruction_id: Optional[str] = None
    memo: Optional[str] = None
    no_mbill_encrypt: Optional[str] = None
    order_id: Optional[str] = None
    pay_amount: Optional[str] = None
    payee_card_no: Optional[str] = None
    payee_full_name: Optional[str] = None
    payee_fund_type: Optional[str] = None
    payee_fund_type_desc: Optional[str] = None
    payee_inst_name: Optional[str] = None
    payee_login_email: Optional[str] = None
    payee_name: Optional[str] = None
    payer_fund_type: Optional[str] = None
    payer_fund_type_desc: Optional[str] = None
    refund_amount: Optional[str] = None
    show_detail: Optional[str] = None
    show_voucher: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
    status_desc: Optional[str] = None
    sub_biz_type: Optional[str] = None
    sub_biz_type_desc: Optional[str] = None
