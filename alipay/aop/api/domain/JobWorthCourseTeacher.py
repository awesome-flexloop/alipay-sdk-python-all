#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JobWorthCourseTeacher(AlipayModel):
    desc: Optional[str] = None
    id_type: Optional[str] = None
    teacher_id: Optional[str] = None
    teacher_name: Optional[str] = None
