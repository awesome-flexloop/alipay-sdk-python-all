#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndirectContactPersonInfo(AlipayModel):
    contact_card_no: Optional[str] = None
    contact_cert_type: Optional[str] = None
    contact_name: Optional[str] = None
    contact_phone_no: Optional[str] = None
