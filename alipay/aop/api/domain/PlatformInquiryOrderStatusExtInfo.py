#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PlatformInquiryOrderStatusExtInfo(AlipayModel):
    alipay_trade_no: Optional[str] = None
    cancel_reason: Optional[str] = None
    chat_url: Optional[str] = None
    complaint: Optional[str] = None
    doctor_avatar: Optional[str] = None
    doctor_inquiry_link_page: Optional[str] = None
    doctor_out_id: Optional[str] = None
    doctor_out_name: Optional[str] = None
    doctor_refuse_reason: Optional[str] = None
    doctor_title: Optional[str] = None
    doctor_type: Optional[str] = None
    first_reply: Optional[str] = None
    gmt_adoption: Optional[str] = None
    gmt_cancel: Optional[str] = None
    gmt_finished: Optional[str] = None
    gmt_paid: Optional[str] = None
    gmt_refund: Optional[str] = None
    gmt_refund_applying: Optional[str] = None
    hospital_name: Optional[str] = None
    inquiry_complete_status: Optional[str] = None
    notice: Optional[str] = None
    product_name: Optional[str] = None
    real_amount: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_reason: Optional[str] = None
    reject_refund_reason: Optional[str] = None
    remind_pay: Optional[str] = None
    reply_content: Optional[str] = None
    service_end_time: Optional[str] = None
