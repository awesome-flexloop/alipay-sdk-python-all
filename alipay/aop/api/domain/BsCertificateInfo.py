#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BsCertificateInfo(AlipayModel):
    certificate_img: Optional[str] = None
    certificate_type: Optional[str] = None
