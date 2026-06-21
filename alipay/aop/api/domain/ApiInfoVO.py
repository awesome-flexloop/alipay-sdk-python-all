#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApiInfoVO(AlipayModel):
    api_desc: Optional[str] = None
    api_name: Optional[str] = None
