#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceTemplateInstanceInitializeModel(AlipayModel):
    biz_business_id: Optional[str] = None
    biz_object_def_json: Optional[str] = None
    idempotent: Optional[str] = None
    need_file: Optional[str] = None
    need_html: Optional[str] = None
    source_system_id: Optional[str] = None
    template_codes: Optional[str] = None
    template_lib_code: Optional[str] = None
    tenant: Optional[str] = None
