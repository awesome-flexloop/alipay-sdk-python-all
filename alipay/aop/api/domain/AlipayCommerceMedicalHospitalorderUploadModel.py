#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MedicalHospitalOrderUploadExtInfo import MedicalHospitalOrderUploadExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHospitalorderUploadModel(AlipayModel):
    amount: Optional[str] = None
    ext_info: Optional[MedicalHospitalOrderUploadExtInfo] = None
    merchant_order_status: Optional[str] = None
    order_create_time: Optional[str] = None
    order_modified_time: Optional[str] = None
    order_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    partner_id: Optional[str] = None
    pay_amount: Optional[str] = None
    tiny_app_id: Optional[str] = None
    trade_no: Optional[str] = None
