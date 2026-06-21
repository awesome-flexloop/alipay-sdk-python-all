#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthFieldApply(AlipayModel):
    api_name: Optional[str] = None
    customer_answer: Optional[str] = None
    field_name: Optional[str] = None
    memo: Optional[str] = None
    package_code: Optional[str] = None
    qps_answer: Optional[str] = None
    scene_code: Optional[str] = None
    tiny_app_template_id: Optional[str] = None
