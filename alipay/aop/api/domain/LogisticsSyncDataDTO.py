#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LogisticsSyncDataDTO(AlipayModel):
    accept_address: Optional[str] = None
    accept_time: Optional[str] = None
    actual_weight: Optional[str] = None
    auth_code: Optional[str] = None
    auth_type: Optional[str] = None
    cancel_reason: Optional[str] = None
    cancel_time: Optional[str] = None
    carrier_company_code: Optional[str] = None
    carrier_company_name: Optional[str] = None
    courier_name: Optional[str] = None
    courier_phone: Optional[str] = None
    discount_amount: Optional[str] = None
    inbound_address: Optional[str] = None
    inbound_time: Optional[str] = None
    insured_weight_amount: Optional[str] = None
    logistics_mail_no: Optional[str] = None
    logistics_no: Optional[str] = None
    main_amount: Optional[str] = None
    op_code: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_logistics_no: Optional[str] = None
    over_weight_amount: Optional[str] = None
    package_amount: Optional[str] = None
    pay_status: Optional[str] = None
    pay_time: Optional[str] = None
    pay_url: Optional[str] = None
    receipt_addition: Optional[str] = None
    receipt_first: Optional[str] = None
    receipt_total: Optional[str] = None
    receive_time: Optional[str] = None
    remark: Optional[str] = None
    sign_time: Optional[str] = None
    signer_address: Optional[str] = None
    signer_name: Optional[str] = None
    signer_phone: Optional[str] = None
    user_need_pay: Optional[str] = None
    user_real_pay: Optional[str] = None
