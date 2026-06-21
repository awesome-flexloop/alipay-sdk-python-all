#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthApiDTO(AlipayModel):
    api_name: Optional[str] = None
    field_name: Optional[str] = None
    package_code: Optional[str] = None
