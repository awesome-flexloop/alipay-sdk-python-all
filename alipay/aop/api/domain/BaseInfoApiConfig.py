#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BaseInfoApiConfig(AlipayModel):
    contact_email: Optional[str] = None
    contact_phone: Optional[str] = None
    logo: Optional[str] = None
    service_name: Optional[str] = None
