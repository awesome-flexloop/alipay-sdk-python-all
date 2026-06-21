#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdTemplateComponentGenerateModel(AlipayModel):
    component_category: Optional[str] = None
    component_type: Optional[str] = None
    emp_id: Optional[str] = None
    enable_edit: Optional[str] = None
    placeholder: Optional[str] = None
    required: Optional[str] = None
    source_system_id: Optional[str] = None
    template_code: Optional[str] = None
    template_version: Optional[str] = None
    tenant: Optional[str] = None
