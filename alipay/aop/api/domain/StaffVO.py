#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DepartmentJobVO import DepartmentJobVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StaffVO(AlipayModel):
    department_jobs: Optional[List[DepartmentJobVO]] = None
    name: Optional[str] = None
    phone: Optional[str] = None
    staff_id: Optional[str] = None
    staff_no: Optional[str] = None
