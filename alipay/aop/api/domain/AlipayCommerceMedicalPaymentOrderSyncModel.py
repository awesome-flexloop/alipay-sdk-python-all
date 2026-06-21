#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalOrderPayChannel import MedicalOrderPayChannel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalPaymentOrderSyncModel(AlipayModel):
    alipay_amount: Optional[str] = None
    alipay_trade_no: Optional[str] = None
    biz_trace_no: Optional[str] = None
    biz_type: Optional[str] = None
    fee_sumamt: Optional[str] = None
    fund_pay: Optional[str] = None
    gmt_paid: Optional[str] = None
    medical_org_name: Optional[str] = None
    medical_org_no: Optional[str] = None
    opt_type: Optional[str] = None
    other_pay_channel: Optional[List[MedicalOrderPayChannel]] = None
    out_biz_no: Optional[str] = None
    own_pay_amt: Optional[str] = None
    pay_code: Optional[str] = None
    payment_city_code: Optional[str] = None
    payment_place: Optional[str] = None
    payment_place_code: Optional[str] = None
    psn_acct_pay: Optional[str] = None
    qr_code: Optional[str] = None
    status: Optional[str] = None
    subject: Optional[str] = None
    sys_service_provider_id: Optional[str] = None
