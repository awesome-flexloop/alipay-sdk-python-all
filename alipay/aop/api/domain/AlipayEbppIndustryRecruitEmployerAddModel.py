#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryRecruitEmployerAddModel(AlipayModel):
    new_register: Optional[str] = None
    open_id: Optional[str] = None
    out_hire_user_id: Optional[str] = None
    register_time: Optional[str] = None
    release_job: Optional[str] = None
    user_id: Optional[str] = None
