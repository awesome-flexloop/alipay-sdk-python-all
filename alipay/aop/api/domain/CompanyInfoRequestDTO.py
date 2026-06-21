#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyInfoRequestDTO(AlipayModel):
    company_code: Optional[str] = None
    erp_instance: Optional[str] = None
    ou_code: Optional[str] = None
