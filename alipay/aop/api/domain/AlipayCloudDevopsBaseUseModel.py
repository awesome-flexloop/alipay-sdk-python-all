#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudDevopsBaseUseModel(AlipayModel):
    condition: Optional[str] = None
    service_code: Optional[str] = None
    sub_code: Optional[str] = None
    sub_name: Optional[str] = None
