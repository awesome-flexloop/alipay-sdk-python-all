#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RegisterNumberCountDTO import RegisterNumberCountDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DoctorRegisterScheduleDateDTO(AlipayModel):
    date: Optional[str] = None
    number_count_list: Optional[List[RegisterNumberCountDTO]] = None
    number_status: Optional[str] = None
    register_date: Optional[str] = None
    register_id: Optional[str] = None
    week_num: Optional[str] = None
