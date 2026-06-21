#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalPaymentQueryResponse(AlipayModel):
    account_amount: Optional[str] = None
    chnl_ord_sn: Optional[str] = None
    error_reason: Optional[str] = None
    gmt_out_create: Optional[str] = None
    gmt_paid: Optional[str] = None
    gov_amount: Optional[str] = None
    insurance_subsidy_amount: Optional[str] = None
    insurance_subsidy_mode: Optional[str] = None
    med_org_ord: Optional[str] = None
    medical_pay_status: Optional[str] = None
    medical_refund_amount: Optional[str] = None
    openapi_app_id: Optional[str] = None
    org_no: Optional[str] = None
    other_amount: Optional[str] = None
    out_trade_no: Optional[str] = None
    own_pay_status: Optional[str] = None
    pay_order_id: Optional[str] = None
    pay_type: Optional[str] = None
    pid: Optional[str] = None
    real_amount: Optional[str] = None
    real_refund_amount: Optional[str] = None
    rels_pay_flag: Optional[str] = None
    rels_pay_user_name: Optional[str] = None
    remark: Optional[str] = None
    request_content: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
