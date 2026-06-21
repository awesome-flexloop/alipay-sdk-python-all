#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ClassInfoVO import ClassInfoVO
from alipay.aop.api.domain.SyllabusStructuredCreateVO import SyllabusStructuredCreateVO
from alipay.aop.api.domain.TeacherVO import TeacherVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCareertrainingNewcourseCreateModel(AlipayModel):
    applicable_population_list: Optional[str] = None
    as_custom_name: Optional[str] = None
    as_times: Optional[str] = None
    category_id_list: Optional[str] = None
    certificate_code_list: Optional[str] = None
    certificate_desc_list: Optional[str] = None
    city_code_list: Optional[str] = None
    consultation_hook: Optional[str] = None
    container_type_list: Optional[str] = None
    course_cover_video: Optional[str] = None
    course_introduction: Optional[str] = None
    course_name: Optional[str] = None
    course_type: Optional[str] = None
    cover_image: Optional[str] = None
    description: Optional[str] = None
    discount_method: Optional[str] = None
    head_image_list: Optional[str] = None
    lm_description: Optional[str] = None
    lsc_sessions: Optional[str] = None
    market_price: Optional[str] = None
    oc_hours: Optional[str] = None
    oc_students_per_class: Optional[str] = None
    org_code: Optional[str] = None
    out_course_id: Optional[str] = None
    plan_rule_list: Optional[List[ClassInfoVO]] = None
    pt_hours: Optional[str] = None
    pt_provide_venue_and_equipment: Optional[str] = None
    relation_degree: Optional[str] = None
    remark: Optional[str] = None
    sale_price: Optional[str] = None
    separate_syllabus: Optional[str] = None
    separate_syllabus_structured: Optional[str] = None
    service_url: Optional[str] = None
    syllabus_rich_text: Optional[str] = None
    syllabus_structured: Optional[List[SyllabusStructuredCreateVO]] = None
    teacher_info: Optional[List[TeacherVO]] = None
    vc_hours: Optional[str] = None
    vc_minutes: Optional[str] = None
    vc_validity_unit: Optional[str] = None
    vc_validity_value: Optional[str] = None
