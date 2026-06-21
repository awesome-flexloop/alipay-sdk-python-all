#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MerchantCertificateInfo import MerchantCertificateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantContactPerson(AlipayModel):
    certificate_info: Optional[MerchantCertificateInfo] = None
    name: Optional[str] = None
    type: Optional[str] = None
