#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrgRoleInfoQuery(AlipayModel):
    node_types: Optional[str] = None
    role_codes: Optional[str] = None
