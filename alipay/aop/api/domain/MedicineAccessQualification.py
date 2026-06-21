#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicineAccessQualification(AlipayModel):
    access_qualification_approval_name: Optional[str] = None
    access_qualification_approval_type: Optional[str] = None
    access_qualification_cert_no: Optional[str] = None
    access_qualification_department: Optional[str] = None
    access_qualification_effective_date: Optional[str] = None
    access_qualification_expiration_date: Optional[str] = None
    access_qualification_image: Optional[str] = None
    access_qualification_person: Optional[str] = None
