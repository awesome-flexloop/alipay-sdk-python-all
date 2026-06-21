#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateRoleInfoModifyModel(AlipayModel):
    inst_id: Optional[str] = None
    role_desc: Optional[str] = None
    role_id: Optional[str] = None
    role_logo: Optional[str] = None
    role_name: Optional[str] = None
    role_type: Optional[str] = None
