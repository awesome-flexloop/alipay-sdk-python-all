#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HmAppointInfo(AlipayModel):
    appoint_age: Optional[str] = None
    appoint_birthday: Optional[str] = None
    appoint_certificate_no: Optional[str] = None
    appoint_certificate_type: Optional[str] = None
    appoint_city: Optional[str] = None
    appoint_description: Optional[str] = None
    appoint_gender: Optional[str] = None
    appoint_hospital: Optional[str] = None
    appoint_hospital_department: Optional[str] = None
    appoint_name: Optional[str] = None
    appoint_number: Optional[str] = None
    appoint_service_type: Optional[str] = None
    appoint_time: Optional[str] = None
