#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MsgData(AlipayModel):
    consultation_order_id: Optional[str] = None
    consultation_time: Optional[str] = None
    doctor_id: Optional[str] = None
    doctor_name: Optional[str] = None
    introduction: Optional[str] = None
    item_code: Optional[str] = None
    latest_conversation_time: Optional[str] = None
    latest_msg_content: Optional[str] = None
    msg_id: Optional[str] = None
    msg_time: Optional[str] = None
    msg_type: Optional[str] = None
    open_id: Optional[str] = None
    patient_id: Optional[str] = None
    patient_name: Optional[str] = None
    redirect_url: Optional[str] = None
    service_end_time: Optional[str] = None
    service_package_id: Optional[str] = None
    service_package_name: Optional[str] = None
    user_id: Optional[str] = None
