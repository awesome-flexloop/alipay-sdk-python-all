#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbasePassportCreateModel(AlipayModel):
    credential: Optional[str] = None
    email: Optional[str] = None
    entity_role_type: Optional[str] = None
    mobile_phone: Optional[str] = None
