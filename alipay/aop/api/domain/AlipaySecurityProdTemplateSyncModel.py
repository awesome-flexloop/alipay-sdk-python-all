#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdTemplateSyncModel(AlipayModel):
    emp_id: Optional[str] = None
    source_system_id: Optional[str] = None
    source_template_code: Optional[str] = None
    source_template_lib_code: Optional[str] = None
    tenant: Optional[str] = None
    tgt_template_code: Optional[str] = None
    tgt_template_lib_code: Optional[str] = None
    tgt_template_name: Optional[str] = None
