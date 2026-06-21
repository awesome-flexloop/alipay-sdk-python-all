#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TicketQRCode(AlipayModel):
    desc: Optional[str] = None
    expire_time: Optional[str] = None
    name: Optional[str] = None
    num: Optional[str] = None
    qrcode: Optional[str] = None
    qrcode_url: Optional[str] = None
    status: Optional[str] = None
    valid_time: Optional[str] = None
