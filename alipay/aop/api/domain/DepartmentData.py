#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DepartmentData(AlipayModel):
    department_disease_info: Optional[str] = None
    department_id: Optional[str] = None
    department_name: Optional[str] = None
    department_tag: Optional[str] = None
    department_type: Optional[str] = None
    department_url: Optional[str] = None
    hospital_name: Optional[str] = None
    parent_department_id: Optional[str] = None
    parent_department_name: Optional[str] = None
