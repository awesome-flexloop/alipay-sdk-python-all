#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MedicalInquiryOrderExtInfo import MedicalInquiryOrderExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataInquiryorderUploadModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_trade_no: Optional[str] = None
    alipay_user_id: Optional[str] = None
    amount: Optional[str] = None
    department_name: Optional[str] = None
    doctor_name: Optional[str] = None
    ext_info: Optional[MedicalInquiryOrderExtInfo] = None
    ext_shift_case_id: Optional[str] = None
    hospital_name: Optional[str] = None
    inquiry_mode: Optional[str] = None
    inquiry_type: Optional[str] = None
    merchant_doctor_id: Optional[str] = None
    merchant_order_link_page: Optional[str] = None
    merchant_order_status: Optional[str] = None
    merchant_user_id: Optional[str] = None
    order_create_time: Optional[str] = None
    order_hidden_flag: Optional[str] = None
    order_modified_time: Optional[str] = None
    order_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    platform_code: Optional[str] = None
    real_amount: Optional[str] = None
    refund_amount: Optional[str] = None
    scheduled_time: Optional[str] = None
