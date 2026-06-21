#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RegisterScheduleDateDTO import RegisterScheduleDateDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HospitalCampusRegisterScheduleInfoDTO(AlipayModel):
    distance: Optional[str] = None
    schedule_date_list: Optional[List[RegisterScheduleDateDTO]] = None
    sub_hospital_shore_name: Optional[str] = None
    sub_hospital_uniq_code: Optional[str] = None
