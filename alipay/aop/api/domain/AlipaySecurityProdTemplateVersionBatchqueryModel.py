#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdTemplateVersionBatchqueryModel(AlipayModel):
    emp_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    source_system_id: Optional[str] = None
    template_code: Optional[str] = None
    tenant: Optional[str] = None
