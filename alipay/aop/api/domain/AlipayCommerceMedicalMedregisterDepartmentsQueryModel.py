#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMedregisterDepartmentsQueryModel(AlipayModel):
    hospital_id: Optional[str] = None
    open_id: Optional[str] = None
    org_id: Optional[str] = None
    out_user_id: Optional[str] = None
    out_user_type: Optional[str] = None
    session_id: Optional[str] = None
