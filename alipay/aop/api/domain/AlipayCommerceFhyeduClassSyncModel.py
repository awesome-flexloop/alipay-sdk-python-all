#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EduClassTeacher import EduClassTeacher
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceFhyeduClassSyncModel(AlipayModel):
    address: Optional[str] = None
    class_name: Optional[str] = None
    class_room_name: Optional[str] = None
    course_id: Optional[str] = None
    course_name: Optional[str] = None
    inst_id: Optional[str] = None
    plan_consume_lessions: Optional[str] = None
    sched_begin_time: Optional[str] = None
    sched_content: Optional[str] = None
    sched_end_time: Optional[str] = None
    sched_id: Optional[str] = None
    student_id: Optional[str] = None
    teacher_list: Optional[List[EduClassTeacher]] = None
