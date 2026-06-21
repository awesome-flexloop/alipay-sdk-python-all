#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Mail(AlipayModel):
    courier_name: Optional[str] = None
    courier_phone_num: Optional[str] = None
    cp_code: Optional[str] = None
    delivery_time: Optional[str] = None
    mail_no: Optional[str] = None
