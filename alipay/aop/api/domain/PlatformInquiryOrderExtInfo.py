#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PlatformInquiryOrderEvaluateInfo import PlatformInquiryOrderEvaluateInfo
from alipay.aop.api.domain.PlatformPlusRegisterInfo import PlatformPlusRegisterInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PlatformInquiryOrderExtInfo(AlipayModel):
    alipay_channel_order_flag: Optional[str] = None
    approve_comment: Optional[str] = None
    channel_desc: Optional[str] = None
    chat_url: Optional[str] = None
    complaint: Optional[str] = None
    doctor_avatar: Optional[str] = None
    doctor_inquiry_link_page: Optional[str] = None
    doctor_title: Optional[str] = None
    doctor_type: Optional[str] = None
    hospital_name: Optional[str] = None
    invoice_url: Optional[str] = None
    medical_inquiry_order_evaluate_info: Optional[PlatformInquiryOrderEvaluateInfo] = None
    order_from: Optional[str] = None
    order_pid: Optional[str] = None
    order_spu: Optional[str] = None
    original_price: Optional[str] = None
    out_biz_no: Optional[str] = None
    plus_register_info: Optional[PlatformPlusRegisterInfo] = None
    product_name: Optional[str] = None
    refund_url: Optional[str] = None
    source: Optional[str] = None
    user_type: Optional[str] = None
