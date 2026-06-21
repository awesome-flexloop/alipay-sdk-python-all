#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TuitionISVPoboBuyerInfo(AlipayModel):
    academic_year: Optional[str] = None
    date_of_birth: Optional[str] = None
    email: Optional[str] = None
    first_name: Optional[str] = None
    full_name: Optional[str] = None
    last_name: Optional[str] = None
    phone_area_code: Optional[str] = None
    phone_number: Optional[str] = None
    student_id: Optional[str] = None
