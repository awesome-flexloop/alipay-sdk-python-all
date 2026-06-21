#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceResult(AlipayModel):
    actual_department: Optional[str] = None
    actual_hospital: Optional[str] = None
    medical_advice: Optional[str] = None
    service_summary_photo_url_list: Optional[str] = None
    special_requirements_record: Optional[str] = None
    survey_attachment_url_list: Optional[str] = None
