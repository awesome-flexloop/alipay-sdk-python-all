#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiPartnerDTO(AlipayModel):
    company_code: Optional[str] = None
    company_name: Optional[str] = None
