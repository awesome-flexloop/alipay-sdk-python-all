#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgmComponentInstanceDTO import AgmComponentInstanceDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceTemplateInstancebycomponentCreateModel(AlipayModel):
    biz_business_id: Optional[str] = None
    component_inst_dtos: Optional[List[AgmComponentInstanceDTO]] = None
    idempotent: Optional[str] = None
    source_system_id: Optional[str] = None
    template_codes: Optional[str] = None
    template_lib_code: Optional[str] = None
    tenant: Optional[str] = None
