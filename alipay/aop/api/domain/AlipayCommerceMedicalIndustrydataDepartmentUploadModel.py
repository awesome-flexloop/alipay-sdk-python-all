#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DepartmentData import DepartmentData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataDepartmentUploadModel(AlipayModel):
    department_list: Optional[List[DepartmentData]] = None
    isv_pid: Optional[str] = None
    request_id: Optional[str] = None
