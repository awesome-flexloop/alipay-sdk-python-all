#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LoginForm(AlipayModel):
    captcha: Optional[str] = None
    id_card_no: Optional[str] = None
    name: Optional[str] = None
    phone_no: Optional[str] = None
    query_password: Optional[str] = None
    service_password: Optional[str] = None
    sms_code: Optional[str] = None
    sms_code_jldx: Optional[str] = None
