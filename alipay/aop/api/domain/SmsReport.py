#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SmsReport(AlipayModel):
    biz_id: Optional[str] = None
    err_code: Optional[str] = None
    err_msg: Optional[str] = None
    out_biz_no: Optional[str] = None
    phone_number: Optional[str] = None
    send_time: Optional[str] = None
    sms_size: Optional[str] = None
    success: Optional[str] = None
