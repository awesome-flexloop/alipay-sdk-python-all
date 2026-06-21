#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdTemplateCreateModel(AlipayModel):
    charge_name: Optional[str] = None
    charge_no: Optional[str] = None
    description: Optional[str] = None
    emp_id: Optional[str] = None
    file_address: Optional[str] = None
    file_name: Optional[str] = None
    participants: Optional[str] = None
    source_system_id: Optional[str] = None
    template_lib_code: Optional[str] = None
    template_name: Optional[str] = None
    tenant: Optional[str] = None
    type: Optional[str] = None
