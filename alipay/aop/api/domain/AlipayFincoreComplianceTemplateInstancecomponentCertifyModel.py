#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceTemplateInstancecomponentCertifyModel(AlipayModel):
    component_code: Optional[str] = None
    domain_name: Optional[str] = None
    nick_name: Optional[str] = None
    secret: Optional[str] = None
    source_system_id: Optional[str] = None
    tenant: Optional[str] = None
    work_no: Optional[str] = None
