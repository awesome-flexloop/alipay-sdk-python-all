#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificateObjects(AlipayModel):
    authority: Optional[str] = None
    certificate_code: Optional[str] = None
    name: Optional[str] = None
    profession: Optional[str] = None
    type: Optional[str] = None
