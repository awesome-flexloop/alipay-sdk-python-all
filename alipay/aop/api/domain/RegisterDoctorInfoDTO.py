#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RegisterNumberCountDTO import RegisterNumberCountDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RegisterDoctorInfoDTO(AlipayModel):
    address: Optional[str] = None
    book_date: Optional[str] = None
    date: Optional[str] = None
    department_id: Optional[str] = None
    department_name: Optional[str] = None
    detail_url: Optional[str] = None
    distance: Optional[str] = None
    doctor_gender: Optional[str] = None
    doctor_id: Optional[str] = None
    doctor_inner_id: Optional[str] = None
    doctor_logo: Optional[str] = None
    doctor_name: Optional[str] = None
    earliest_date: Optional[str] = None
    education_title: Optional[str] = None
    hos_grade: Optional[str] = None
    hos_uinq_code: Optional[str] = None
    hospital_address: Optional[str] = None
    hospital_dep_feature_tags: Optional[str] = None
    hospital_id: Optional[str] = None
    hospital_name: Optional[str] = None
    number_count_list: Optional[List[RegisterNumberCountDTO]] = None
    number_status: Optional[str] = None
    platform_code: Optional[str] = None
    proficiency: Optional[str] = None
    register_date: Optional[str] = None
    schedule_status: Optional[str] = None
    title: Optional[str] = None
    week_num: Optional[str] = None
