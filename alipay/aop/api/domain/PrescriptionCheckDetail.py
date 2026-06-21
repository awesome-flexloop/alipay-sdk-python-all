#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Diagnosis import Diagnosis
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrescriptionCheckDetail(AlipayModel):
    check_code: Optional[str] = None
    check_content: Optional[str] = None
    check_title: Optional[str] = None
    recommended_diagnosis_list: Optional[List[Diagnosis]] = None
    solve_level: Optional[str] = None
