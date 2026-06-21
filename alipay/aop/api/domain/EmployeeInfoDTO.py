#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EmployeeAccountingEntityDTO import EmployeeAccountingEntityDTO
from alipay.aop.api.domain.EmployeeDepartmentDTO import EmployeeDepartmentDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EmployeeInfoDTO(AlipayModel):
    accounting_entity_list: Optional[List[EmployeeAccountingEntityDTO]] = None
    activate: Optional[str] = None
    department_list: Optional[List[EmployeeDepartmentDTO]] = None
    email: Optional[str] = None
    employee_cert_no: Optional[str] = None
    employee_cert_type: Optional[str] = None
    employee_id: Optional[str] = None
    employee_name: Optional[str] = None
    employee_no: Optional[str] = None
    encrypt_cert_no: Optional[str] = None
    encrypt_mobile: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    invoice_email: Optional[str] = None
    iot_face_status: Optional[str] = None
    iot_unique_id: Optional[str] = None
    iot_vid: Optional[str] = None
    job_level_show: Optional[str] = None
    label_names: Optional[str] = None
    mobile: Optional[str] = None
    open_id: Optional[str] = None
    profiles: Optional[str] = None
    role_list: Optional[str] = None
    tl_employee_id: Optional[str] = None
    user_id: Optional[str] = None
