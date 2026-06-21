#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalDoctorRecommendQueryModel(AlipayModel):
    channel_code: Optional[str] = None
    city_code: Optional[str] = None
    district_code: Optional[str] = None
    exclude_doctor_id: Optional[str] = None
    experiment_name: Optional[str] = None
    hdf_department_name: Optional[str] = None
    hdf_disease_name: Optional[str] = None
    hdf_tag_code: Optional[str] = None
    limit: Optional[str] = None
    need_case: Optional[str] = None
    open_id: Optional[str] = None
    operation: Optional[str] = None
    patient_age: Optional[str] = None
    patient_sex: Optional[str] = None
    pregnant_receive: Optional[str] = None
    price: Optional[str] = None
    province_code: Optional[str] = None
    scene_code: Optional[str] = None
    title: Optional[str] = None
    user_id: Optional[str] = None
