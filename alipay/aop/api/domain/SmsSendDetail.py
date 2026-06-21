#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SmsSendDetail(AlipayModel):
    content: Optional[str] = None
    out_biz_no: Optional[str] = None
    phone_number: Optional[str] = None
    send_date: Optional[str] = None
    sms_code: Optional[str] = None
    sms_desc: Optional[str] = None
    template_code: Optional[str] = None
