#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CourseTagVO import CourseTagVO
from alipay.aop.api.domain.TeacherVO import TeacherVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CourseVO(AlipayModel):
    audit_status: Optional[str] = None
    category_id: Optional[str] = None
    category_id_list: Optional[str] = None
    certificate_code_list: Optional[str] = None
    certification_course: Optional[str] = None
    city_code_list: Optional[str] = None
    course_cover_video: Optional[str] = None
    course_end_date: Optional[str] = None
    course_id: Optional[str] = None
    course_max_price: Optional[str] = None
    course_min_price: Optional[str] = None
    course_name: Optional[str] = None
    course_notes: Optional[str] = None
    course_selling_points: Optional[str] = None
    course_start_date: Optional[str] = None
    course_status: Optional[str] = None
    course_tags: Optional[List[CourseTagVO]] = None
    description: Optional[str] = None
    details_image_list: Optional[str] = None
    has_trial: Optional[str] = None
    head_image_list: Optional[str] = None
    industry_show_status: Optional[str] = None
    org_code: Optional[str] = None
    out_course_id: Optional[str] = None
    remark: Optional[str] = None
    service_url: Optional[str] = None
    student_requirement: Optional[str] = None
    teacher_info: Optional[List[TeacherVO]] = None
