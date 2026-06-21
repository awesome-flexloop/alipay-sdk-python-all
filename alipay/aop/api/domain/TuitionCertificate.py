#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TuitionUserName import TuitionUserName
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TuitionCertificate(AlipayModel):
    certificate_no: Optional[str] = None
    certificate_type: Optional[str] = None
    effective_date: Optional[str] = None
    expire_date: Optional[str] = None
    holder_name: Optional[TuitionUserName] = None
