#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DepartmentJobCreateVO import DepartmentJobCreateVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StaffInfoVO(AlipayModel):
    alipay_account: Optional[str] = None
    community_ids: Optional[str] = None
    department_jobs: Optional[List[DepartmentJobCreateVO]] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    open_saas: Optional[str] = None
    phone: Optional[str] = None
    request_id: Optional[str] = None
    staff_id: Optional[str] = None
    staff_no: Optional[str] = None
    user_id: Optional[str] = None
