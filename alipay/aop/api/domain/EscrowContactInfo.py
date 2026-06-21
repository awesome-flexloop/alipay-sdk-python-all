#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EscrowContactInfo(AlipayModel):
    contact_email: Optional[str] = None
    contact_mobile: Optional[str] = None
    contact_name: Optional[str] = None
    detail_address: Optional[str] = None
