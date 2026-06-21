#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EmployeeBatchAddDTO(AlipayModel):
    accounting_entity_ids: Optional[str] = None
    department_ids: Optional[str] = None
    employee_cert_no: Optional[str] = None
    employee_cert_type: Optional[str] = None
    employee_email: Optional[str] = None
    employee_mobile: Optional[str] = None
    employee_name: Optional[str] = None
    employee_no: Optional[str] = None
    encrypt_cert_no: Optional[str] = None
    encrypt_mobile: Optional[str] = None
    label_names: Optional[str] = None
    profiles: Optional[str] = None
    role_list: Optional[str] = None
