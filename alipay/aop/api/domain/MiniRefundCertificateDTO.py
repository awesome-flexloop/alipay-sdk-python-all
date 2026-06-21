#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniRefundCertificateDTO(AlipayModel):
    certificate_id: Optional[str] = None
    serial_no: Optional[str] = None
