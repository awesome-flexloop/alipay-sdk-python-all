#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdTemplateFilepreviewurlGenerateModel(AlipayModel):
    emp_id: Optional[str] = None
    file_key: Optional[str] = None
    source_system_id: Optional[str] = None
    tenant: Optional[str] = None
