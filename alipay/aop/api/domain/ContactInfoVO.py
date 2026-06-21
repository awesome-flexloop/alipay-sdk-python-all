#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContactInfoVO(AlipayModel):
    contact_name: Optional[str] = None
    encryption_content: Optional[str] = None
    phone_number: Optional[str] = None
