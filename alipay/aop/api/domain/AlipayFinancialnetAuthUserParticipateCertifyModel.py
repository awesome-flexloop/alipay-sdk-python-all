#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthUserParticipateCertifyModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    name: Optional[str] = None
    phone: Optional[str] = None
    region_code: Optional[str] = None
    source: Optional[str] = None
