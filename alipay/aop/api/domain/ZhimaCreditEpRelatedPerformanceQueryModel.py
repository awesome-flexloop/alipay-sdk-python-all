#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpRelatedPerformanceQueryModel(AlipayModel):
    company_key: Optional[str] = None
    product_code: Optional[str] = None
    ry_cert_no: Optional[str] = None
    ry_cert_no_md_5: Optional[str] = None
    ry_cert_no_sha_256: Optional[str] = None
    ry_name: Optional[str] = None
