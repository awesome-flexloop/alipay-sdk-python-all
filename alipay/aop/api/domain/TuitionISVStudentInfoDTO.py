#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TuitionISVStudentInfoDTO(AlipayModel):
    email: Optional[str] = None
    entrance_date: Optional[str] = None
    first_name: Optional[str] = None
    identity_card_number: Optional[str] = None
    last_name: Optional[str] = None
    length_of_schooling: Optional[str] = None
    student_name: Optional[str] = None
    student_number: Optional[str] = None
    student_phone_number: Optional[str] = None
