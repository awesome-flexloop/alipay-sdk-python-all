#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndirectFinancialOrgInfo(AlipayModel):
    financial_org_cert_img: Optional[str] = None
    financial_org_type: Optional[str] = None
