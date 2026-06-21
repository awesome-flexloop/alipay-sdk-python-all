#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubDepartmentInfoVO import SubDepartmentInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DepartmentInfoVO(AlipayModel):
    child_department_list: Optional[List[SubDepartmentInfoVO]] = None
    depart_doctor_num: Optional[str] = None
    depart_id: Optional[str] = None
    depart_logo: Optional[str] = None
    depart_name: Optional[str] = None
    parent_depart_id: Optional[str] = None
