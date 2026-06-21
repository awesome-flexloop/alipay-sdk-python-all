#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniCertificateUseInfo(AlipayModel):
    amount: Optional[str] = None
    certificate_id: Optional[str] = None
    certificate_sequence_id: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    use_time: Optional[str] = None
