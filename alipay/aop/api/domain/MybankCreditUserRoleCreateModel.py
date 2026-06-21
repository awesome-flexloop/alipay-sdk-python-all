#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditUserRoleCreateModel(AlipayModel):
    entity_code: Optional[str] = None
    entity_code_open_id: Optional[str] = None
    entity_name: Optional[str] = None
    entity_type: Optional[str] = None
    ext_data: Optional[str] = None
    scene_type: Optional[str] = None
