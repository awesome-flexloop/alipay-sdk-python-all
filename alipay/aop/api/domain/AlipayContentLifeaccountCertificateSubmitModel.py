#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CertificateRequest import CertificateRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentLifeaccountCertificateSubmitModel(AlipayModel):
    certificate: Optional[CertificateRequest] = None
    hdf_id_encrypted: Optional[str] = None
    public_id: Optional[str] = None
