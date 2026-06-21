#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserCompanyDTO(AlipayModel):
    entity_id: Optional[str] = None
    entity_name: Optional[str] = None
    passport_id: Optional[str] = None
    work_order_permission: Optional[str] = None
