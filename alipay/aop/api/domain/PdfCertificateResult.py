#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CaSdnDTO import CaSdnDTO
from alipay.aop.api.domain.CommonListDTO import CommonListDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PdfCertificateResult(AlipayModel):
    ca_issuer: Optional[CaSdnDTO] = None
    ca_subject: Optional[CaSdnDTO] = None
    failed_reason: Optional[List[CommonListDTO]] = None
    issuer_dn: Optional[str] = None
    not_after: Optional[str] = None
    not_before: Optional[str] = None
    public_key_format: Optional[str] = None
    serial_number: Optional[str] = None
    sign_cert_version: Optional[str] = None
    sign_date: Optional[str] = None
    sign_name: Optional[str] = None
    subject_dn: Optional[str] = None
    time_stamp_date: Optional[str] = None
    verified: Optional[str] = None
    verify_signature: Optional[str] = None
    verify_timestamp_imprint: Optional[str] = None
