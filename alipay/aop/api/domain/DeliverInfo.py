#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliverInfo(AlipayModel):
    recipients_address: Optional[str] = None
    recipients_address_code: Optional[str] = None
    recipients_name: Optional[str] = None
    recipients_phone: Optional[str] = None
