#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GFAOpenAPIAmortizeExtInfo import GFAOpenAPIAmortizeExtInfo
from alipay.aop.api.domain.GFAOpenAPIOuterTaxInfo import GFAOpenAPIOuterTaxInfo
from alipay.aop.api.domain.GFAOpenAPIParticipantInfo import GFAOpenAPIParticipantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GFAOpenAPIBillAcceptance(AlipayModel):
    accept_uniq_no: Optional[str] = None
    amortize_ext_info: Optional[GFAOpenAPIAmortizeExtInfo] = None
    ar_no: Optional[str] = None
    bill_amount: Optional[str] = None
    biz_ev_code: Optional[str] = None
    biz_pd_code: Optional[str] = None
    cnl_ev_code: Optional[str] = None
    cnl_pd_code: Optional[str] = None
    currency: Optional[str] = None
    event_code: Optional[str] = None
    gmt_pay: Optional[str] = None
    gmt_receive: Optional[str] = None
    gmt_service: Optional[str] = None
    high_precision_bill_amount: Optional[str] = None
    nonpayment_amount: Optional[str] = None
    out_bill_no: Optional[str] = None
    out_business_no: Optional[str] = None
    outer_tax_source: Optional[str] = None
    pay_status: Optional[str] = None
    payee_participant: Optional[GFAOpenAPIParticipantInfo] = None
    payer_participant: Optional[GFAOpenAPIParticipantInfo] = None
    product_code: Optional[str] = None
    properties: Optional[str] = None
    real_amount: Optional[str] = None
    rel_out_bill_no: Optional[str] = None
    rel_out_business_no: Optional[str] = None
    service_amount: Optional[str] = None
    service_amount_new: Optional[str] = None
    service_type: Optional[str] = None
    settle_participant: Optional[GFAOpenAPIParticipantInfo] = None
    sign_participant: Optional[GFAOpenAPIParticipantInfo] = None
    sub_out_business_no: Optional[str] = None
    system_origin: Optional[str] = None
    tax_info: Optional[GFAOpenAPIOuterTaxInfo] = None
    tnt_inst_id: Optional[str] = None
