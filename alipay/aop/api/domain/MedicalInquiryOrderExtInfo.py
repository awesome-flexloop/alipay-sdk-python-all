#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MedicalInquiryOrderEvaluateInfo import MedicalInquiryOrderEvaluateInfo
from alipay.aop.api.domain.PlusRegisterInfo import PlusRegisterInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalInquiryOrderExtInfo(AlipayModel):
    alipay_channel_order_flag: Optional[str] = None
    approve_comment: Optional[str] = None
    chat_url: Optional[str] = None
    doctor_inquiry_link_page: Optional[str] = None
    invoice_url: Optional[str] = None
    medical_inquiry_order_evaluate_info: Optional[MedicalInquiryOrderEvaluateInfo] = None
    order_pid: Optional[str] = None
    plus_register_info: Optional[PlusRegisterInfo] = None
    refund_url: Optional[str] = None
    source: Optional[str] = None
