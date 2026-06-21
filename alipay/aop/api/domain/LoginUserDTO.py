#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LabelDTO import LabelDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LoginUserDTO(AlipayModel):
    ip_role_id: Optional[str] = None
    tenant_ext_info: Optional[LabelDTO] = None
    tenant_id: Optional[str] = None
    tenant_name: Optional[str] = None
    tenant_status: Optional[str] = None
