#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApprovedInfo(AlipayModel):
    application_no: Optional[str] = None
    approval_letter_url: Optional[str] = None
    imm_code: Optional[str] = None
    imm_fullname: Optional[str] = None
    imm_position: Optional[str] = None
    note: Optional[str] = None
    payment_confirm_url: Optional[str] = None
    receipt_url: Optional[str] = None
    remark: Optional[str] = None
    status: Optional[str] = None
    status_date_time: Optional[str] = None
    tm_6_url: Optional[str] = None
    tm_88_url: Optional[str] = None
