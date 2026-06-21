#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenBpaasServiceBindModel(AlipayModel):
    bpaas_app_id: Optional[str] = None
    bpaas_app_version: Optional[str] = None
    service_code: Optional[str] = None
    service_version: Optional[str] = None
