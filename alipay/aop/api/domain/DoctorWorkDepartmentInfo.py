#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DoctorWorkDepartmentInfo(AlipayModel):
    department_id: Optional[str] = None
    department_name: Optional[str] = None
