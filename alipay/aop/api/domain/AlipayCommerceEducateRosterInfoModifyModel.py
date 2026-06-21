#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EduDepartmentNode import EduDepartmentNode
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateRosterInfoModifyModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_no_tail: Optional[str] = None
    cert_type: Optional[str] = None
    department_info: Optional[List[EduDepartmentNode]] = None
    email: Optional[str] = None
    employee_no: Optional[str] = None
    expire_time: Optional[str] = None
    gender: Optional[str] = None
    inst_id: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    node_id_list: Optional[str] = None
    role_name: Optional[str] = None
    role_name_list: Optional[str] = None
    role_type: Optional[str] = None
    roster_id: Optional[str] = None
