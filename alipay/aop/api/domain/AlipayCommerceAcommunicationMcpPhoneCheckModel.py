#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationMcpPhoneCheckModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    city: Optional[str] = None
    face: Optional[str] = None
    mobile: Optional[str] = None
    open_id: Optional[str] = None
