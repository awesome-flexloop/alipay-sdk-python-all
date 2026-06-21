#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DoctorWorkDepartmentInfo import DoctorWorkDepartmentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DoctorWorkInfo(AlipayModel):
    department_info: Optional[List[DoctorWorkDepartmentInfo]] = None
    hospital_id: Optional[str] = None
    hospital_name: Optional[str] = None
