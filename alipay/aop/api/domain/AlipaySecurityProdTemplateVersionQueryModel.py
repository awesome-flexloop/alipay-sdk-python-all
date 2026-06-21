#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdTemplateVersionQueryModel(AlipayModel):
    emp_id: Optional[str] = None
    need_pdf: Optional[str] = None
    source_system_id: Optional[str] = None
    template_code: Optional[str] = None
    tenant: Optional[str] = None
    version_no: Optional[str] = None
