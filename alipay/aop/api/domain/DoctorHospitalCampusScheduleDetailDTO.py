#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DoctorDepartmentScheduleDetailDTO import DoctorDepartmentScheduleDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DoctorHospitalCampusScheduleDetailDTO(AlipayModel):
    department_schedule_list: Optional[List[DoctorDepartmentScheduleDetailDTO]] = None
    distance: Optional[str] = None
    hospital_id: Optional[str] = None
    platform_code: Optional[str] = None
    sub_hospital_shore_name: Optional[str] = None
    sub_hospital_uniq_code: Optional[str] = None
