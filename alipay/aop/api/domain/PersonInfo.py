#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PersonInfo(AlipayModel):
    cert_effective_date: Optional[str] = None
    cert_expiration_date: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    name: Optional[str] = None
    phone_no: Optional[str] = None
