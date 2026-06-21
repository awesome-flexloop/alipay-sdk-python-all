#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReceiveInfoVO(AlipayModel):
    mail_address: Optional[str] = None
    mail_name: Optional[str] = None
    mail_phone: Optional[str] = None
    receive_email: Optional[str] = None
