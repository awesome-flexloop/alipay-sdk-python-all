#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DepartmentInfoDTO(AlipayModel):
    department_code: Optional[str] = None
    department_id: Optional[str] = None
    department_name: Optional[str] = None
    dept_charge_employee_id: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    parent_department_id: Optional[str] = None
