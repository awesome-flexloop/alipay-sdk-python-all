#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateRoleInfoDeleteModel(AlipayModel):
    inst_id: Optional[str] = None
    role_id: Optional[str] = None
