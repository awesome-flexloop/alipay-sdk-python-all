#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CertificateInfo import CertificateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCityserviceIndustrymsgAuthBatchqueryModel(AlipayModel):
    certificate_info_list: Optional[List[CertificateInfo]] = None
    industry_type: Optional[str] = None
