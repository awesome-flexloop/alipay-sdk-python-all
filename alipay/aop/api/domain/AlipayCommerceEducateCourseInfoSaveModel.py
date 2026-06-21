#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCourseInfoSaveModel(AlipayModel):
    course_desc: Optional[str] = None
    course_id: Optional[str] = None
    course_name: Optional[str] = None
    day_of_week: Optional[str] = None
    inst_id: Optional[str] = None
    node_id_list: Optional[str] = None
    period_no_list: Optional[str] = None
    place_out_biz_no: Optional[str] = None
    semester_id: Optional[str] = None
    status: Optional[str] = None
    teacher_employee_no: Optional[str] = None
    week_list: Optional[str] = None
