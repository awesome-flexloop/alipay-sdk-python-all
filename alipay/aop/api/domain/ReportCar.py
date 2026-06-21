#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Person import Person
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReportCar(AlipayModel):
    assessor: Optional[Person] = None
    driver: Optional[Person] = None
    frame_no: Optional[str] = None
    garage_address: Optional[str] = None
    garage_name: Optional[str] = None
    garage_phone_no: Optional[str] = None
    garage_type: Optional[str] = None
    license_no: Optional[str] = None
    survey_first_commit_date: Optional[str] = None
    survey_last_commit_date: Optional[str] = None
    surveyor: Optional[Person] = None
