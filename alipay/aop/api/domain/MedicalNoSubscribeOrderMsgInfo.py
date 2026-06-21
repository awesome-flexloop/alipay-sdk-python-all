#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalNoSubscribeOrderMsgInfo(AlipayModel):
    check_item: Optional[str] = None
    check_time: Optional[str] = None
    check_time_slot: Optional[str] = None
    current_num: Optional[str] = None
    department: Optional[str] = None
    dept_loc: Optional[str] = None
    hospital: Optional[str] = None
    medical_num: Optional[str] = None
    merchant_order_link_page: Optional[str] = None
    msg_popup_url: Optional[str] = None
    patient: Optional[str] = None
    pay_amount: Optional[str] = None
    refund_amount: Optional[str] = None
    scheduled_time: Optional[str] = None
    scheduled_time_slot: Optional[str] = None
    summary_tip: Optional[str] = None
    wait_pay_amount: Optional[str] = None
