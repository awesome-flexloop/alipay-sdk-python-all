#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.JobWorthCourseChapter import JobWorthCourseChapter
from alipay.aop.api.domain.JobWorthCourseTeacher import JobWorthCourseTeacher
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerJobworthCourseCreateModel(AlipayModel):
    course_chapter_list: Optional[List[JobWorthCourseChapter]] = None
    course_desc: Optional[str] = None
    course_desc_pic: Optional[str] = None
    course_id: Optional[str] = None
    course_pic: Optional[str] = None
    course_title: Optional[str] = None
    public_id: Optional[str] = None
    teacher_list: Optional[List[JobWorthCourseTeacher]] = None
