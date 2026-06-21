#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdTemplateVersionCopyModel(AlipayModel):
    emp_id: Optional[str] = None
    source_system_id: Optional[str] = None
    tenant: Optional[str] = None
    voucher_id: Optional[str] = None
