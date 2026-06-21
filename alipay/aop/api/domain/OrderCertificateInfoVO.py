#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderCertificateInfoVO(AlipayModel):
    certificate_id: Optional[str] = None
    gmt_active: Optional[str] = None
    gmt_expired: Optional[str] = None
    use_time: Optional[str] = None
