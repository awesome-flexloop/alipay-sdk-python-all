#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrgRoleQuery(AlipayModel):
    node_code: Optional[str] = None
    node_type: Optional[str] = None
    role: Optional[str] = None
    tnt_inst_id: Optional[str] = None
