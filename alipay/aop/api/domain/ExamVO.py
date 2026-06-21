#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExamAttrsItemVO import ExamAttrsItemVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExamVO(AlipayModel):
    audit_status: Optional[str] = None
    certificate_code_list: Optional[str] = None
    city_code_list: Optional[str] = None
    description: Optional[str] = None
    details: Optional[str] = None
    exam_attrs: Optional[List[ExamAttrsItemVO]] = None
    exam_id: Optional[str] = None
    exam_name: Optional[str] = None
    exam_status: Optional[str] = None
    exam_time_notes: Optional[str] = None
    head_image_list: Optional[str] = None
    industry_show_status: Optional[str] = None
    max_price: Optional[str] = None
    min_price: Optional[str] = None
    org_code: Optional[str] = None
    out_exam_id: Optional[str] = None
    registration_end_date: Optional[str] = None
    registration_notes: Optional[str] = None
    registration_requirement: Optional[str] = None
    registration_start_date: Optional[str] = None
    registration_steps: Optional[str] = None
    remark: Optional[str] = None
    service_url: Optional[str] = None
