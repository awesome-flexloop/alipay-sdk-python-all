#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DoctorRegisterScheduleDateDTO import DoctorRegisterScheduleDateDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DoctorDepartmentScheduleDetailDTO(AlipayModel):
    department_id: Optional[str] = None
    department_name: Optional[str] = None
    schedule_date_list: Optional[List[DoctorRegisterScheduleDateDTO]] = None
