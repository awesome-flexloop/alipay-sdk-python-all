#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CertificateInstanceAmountInfo import CertificateInstanceAmountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificateSerialInfo(AlipayModel):
    amount_info: Optional[CertificateInstanceAmountInfo] = None
    serial_no: Optional[str] = None
    status: Optional[str] = None
