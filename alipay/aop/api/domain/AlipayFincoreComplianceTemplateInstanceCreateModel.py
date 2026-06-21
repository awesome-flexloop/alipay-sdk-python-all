#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceTemplateInstanceCreateModel(AlipayModel):
    biz_business_id: Optional[str] = None
    biz_object_def_json: Optional[str] = None
    emp_id: Optional[str] = None
    emp_name: Optional[str] = None
    source_system_id: Optional[str] = None
    template_lib_code: Optional[str] = None
    tenant: Optional[str] = None
