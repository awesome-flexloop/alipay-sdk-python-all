#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbasePassinfoLogininfoQueryModel(AlipayModel):
    ob_auth_token: Optional[str] = None
    renew: Optional[str] = None
    role_type: Optional[str] = None
