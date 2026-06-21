#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommercializationCertificateInfo(AlipayModel):
    code: Optional[str] = None
    total_times: Optional[str] = None
