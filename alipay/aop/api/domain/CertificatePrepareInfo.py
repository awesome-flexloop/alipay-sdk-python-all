#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CertificateInstanceAmountInfo import CertificateInstanceAmountInfo
from alipay.aop.api.domain.CertificateSkuInfo import CertificateSkuInfo
from alipay.aop.api.domain.CertificateTimesCardInfo import CertificateTimesCardInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificatePrepareInfo(AlipayModel):
    amount_info: Optional[CertificateInstanceAmountInfo] = None
    certificate_id: Optional[str] = None
    encrypted_code: Optional[str] = None
    order_id: Optional[str] = None
    sku_info: Optional[CertificateSkuInfo] = None
    times_card_info: Optional[CertificateTimesCardInfo] = None
    valid_begin_time: Optional[str] = None
    valid_end_time: Optional[str] = None
