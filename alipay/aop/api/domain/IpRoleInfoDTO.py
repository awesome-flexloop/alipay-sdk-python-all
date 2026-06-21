#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IpRoleInfoDTO(AlipayModel):
    gmt_create: Optional[str] = None
    ip_role_id: Optional[str] = None
    job: Optional[str] = None
    phone: Optional[str] = None
    real_name: Optional[str] = None
    reg_from: Optional[str] = None
    remark: Optional[str] = None
    work_no: Optional[str] = None
