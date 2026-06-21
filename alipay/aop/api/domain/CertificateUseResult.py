#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CertificateInstanceAmountInfo import CertificateInstanceAmountInfo
from alipay.aop.api.domain.CertificateSerialInfo import CertificateSerialInfo
from alipay.aop.api.domain.CertificateSkuInfo import CertificateSkuInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificateUseResult(AlipayModel):
    amount_info: Optional[CertificateInstanceAmountInfo] = None
    certificate_id: Optional[str] = None
    code: Optional[str] = None
    encrypted_code: Optional[str] = None
    msg: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    result: Optional[str] = None
    serial_info_list: Optional[List[CertificateSerialInfo]] = None
    sku_info: Optional[CertificateSkuInfo] = None
    use_order_no: Optional[str] = None
