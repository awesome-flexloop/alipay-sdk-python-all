#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EduNodeInfo import EduNodeInfo
from alipay.aop.api.domain.EduPeriodInfo import EduPeriodInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduCourseInfo(AlipayModel):
    course_desc: Optional[str] = None
    course_id: Optional[str] = None
    course_name: Optional[str] = None
    day_of_week: Optional[str] = None
    inst_id: Optional[str] = None
    node_list: Optional[List[EduNodeInfo]] = None
    period_info: Optional[EduPeriodInfo] = None
    period_no_list: Optional[str] = None
    place_id: Optional[str] = None
    place_name: Optional[str] = None
    place_out_biz_no: Optional[str] = None
    semester_id: Optional[str] = None
    semester_name: Optional[str] = None
    teacher_employee_no: Optional[str] = None
    teacher_roster_id: Optional[str] = None
    teacher_roster_name: Optional[str] = None
    week_list: Optional[str] = None
