#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecommendDoctorScmDetail(AlipayModel):
    biz_scm: Optional[str] = None
    doctor_id: Optional[str] = None
    doctor_inner_id: Optional[str] = None
    med_ora_scm: Optional[str] = None
