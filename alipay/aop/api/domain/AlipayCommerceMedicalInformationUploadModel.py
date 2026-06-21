#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInformationUploadModel(AlipayModel):
    auth_code: Optional[str] = None
    auth_type: Optional[str] = None
    body: Optional[str] = None
    buyer_id: Optional[str] = None
    extend_params: Optional[str] = None
    gmt_out_create: Optional[str] = None
    industry: Optional[str] = None
    is_insurance: Optional[str] = None
    medical_card_id: Optional[str] = None
    medical_card_inst_id: Optional[str] = None
    open_id: Optional[str] = None
    org_name: Optional[str] = None
    org_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    patient_card_no: Optional[str] = None
    patient_card_type: Optional[str] = None
    patient_mobile: Optional[str] = None
    patient_name: Optional[str] = None
    request_content: Optional[str] = None
    scene: Optional[str] = None
    seller_id: Optional[str] = None
    serial_no: Optional[str] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None
