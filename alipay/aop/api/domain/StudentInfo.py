#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StudentInfo(AlipayModel):
    city_no: Optional[str] = None
    class_name: Optional[str] = None
    college_name: Optional[str] = None
    college_no: Optional[str] = None
    degree: Optional[str] = None
    departments: Optional[str] = None
    gmt_enrollment: Optional[str] = None
    gmt_graduation: Optional[str] = None
    major: Optional[str] = None
    student_id: Optional[str] = None
