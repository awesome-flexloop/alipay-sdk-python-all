#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RegisterDoctorInfoDTO import RegisterDoctorInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RegisterScheduleDateDTO(AlipayModel):
    date: Optional[str] = None
    doctor_info_list: Optional[List[RegisterDoctorInfoDTO]] = None
    number_status: Optional[str] = None
    register_date: Optional[str] = None
    schedule_desc: Optional[str] = None
    week_num: Optional[str] = None
