#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberShip(AlipayModel):
    bank_card_no: Optional[str] = None
    cert_no: Optional[str] = None
    email: Optional[str] = None
    mac: Optional[str] = None
    mobile_phone_no: Optional[str] = None
