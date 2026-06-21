#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntsignUserCreateModel(AlipayModel):
    app_name: Optional[str] = None
    business_line_code: Optional[str] = None
    cert_number: Optional[str] = None
    scene_code: Optional[str] = None
    tenant: Optional[str] = None
    user_cert_type: Optional[str] = None
    user_name: Optional[str] = None
    user_type: Optional[str] = None
