#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CertFields import CertFields
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertAuditResult(AlipayModel):
    authority_check_retcode: Optional[str] = None
    authority_check_retmessage: Optional[str] = None
    authority_check_suggest: Optional[str] = None
    cert_face_suggest: Optional[str] = None
    compliance_suggest: Optional[str] = None
    ocr: Optional[CertFields] = None
    ocr_check_suggest: Optional[str] = None
