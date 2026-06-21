#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitQueryComponent(AlipayModel):
    channel: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    skip_voucher_info: Optional[str] = None
    source: Optional[str] = None
