#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalEmployeeSyncModel(AlipayModel):
    employee_identity: Optional[str] = None
    first_dept_id: Optional[str] = None
    main_dept_id: Optional[str] = None
    reporting_to: Optional[str] = None
    second_dept_id: Optional[str] = None
    status: Optional[str] = None
    system_name: Optional[str] = None
    third_dept_id: Optional[str] = None
    work_no: Optional[str] = None
