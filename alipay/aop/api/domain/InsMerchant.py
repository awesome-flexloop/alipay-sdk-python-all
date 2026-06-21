#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsMerchant(AlipayModel):
    name: Optional[str] = None
    service_phone: Optional[str] = None
    short_name: Optional[str] = None
