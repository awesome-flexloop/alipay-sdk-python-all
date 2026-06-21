#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EduDepartmentNode import EduDepartmentNode
from alipay.aop.api.domain.EduNodeInfo import EduNodeInfo
from alipay.aop.api.domain.EduRoleInfo import EduRoleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduRosterInfo(AlipayModel):
    bind_status: Optional[str] = None
    cert_no: Optional[str] = None
    cert_no_tail: Optional[str] = None
    cert_type: Optional[str] = None
    department_info: Optional[EduDepartmentNode] = None
    department_info_list: Optional[List[EduDepartmentNode]] = None
    email: Optional[str] = None
    employee_no: Optional[str] = None
    expire_time: Optional[str] = None
    gender: Optional[str] = None
    inst_id: Optional[str] = None
    inst_name: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    node_info_list: Optional[List[EduNodeInfo]] = None
    role_info_list: Optional[List[EduRoleInfo]] = None
    role_name: Optional[str] = None
    role_type: Optional[str] = None
    roster_id: Optional[str] = None
