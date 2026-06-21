#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsCertificate(AlipayModel):
    certificate_id: Optional[str] = None
    certificate_type: Optional[str] = None
    certificate_value: Optional[str] = None
