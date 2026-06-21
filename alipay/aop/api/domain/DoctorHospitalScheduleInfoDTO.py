#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DoctorHospitalCampusScheduleDetailDTO import DoctorHospitalCampusScheduleDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DoctorHospitalScheduleInfoDTO(AlipayModel):
    hospital_name: Optional[str] = None
    main_hos_uniq_code: Optional[str] = None
    sub_hospital_register_info_list: Optional[List[DoctorHospitalCampusScheduleDetailDTO]] = None
