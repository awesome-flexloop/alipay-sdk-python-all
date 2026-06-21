#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsCreateCertificateRequest import InsCreateCertificateRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsMarketingCertificateBatchcreateModel(AlipayModel):
    ins_create_certificate_requests: Optional[List[InsCreateCertificateRequest]] = None
