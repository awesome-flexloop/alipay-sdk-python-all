#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CertificateSerialInfo import CertificateSerialInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificateTimesCardInfo(AlipayModel):
    serial_info_list: Optional[List[CertificateSerialInfo]] = None
    total_count: Optional[str] = None
    used_count: Optional[str] = None
