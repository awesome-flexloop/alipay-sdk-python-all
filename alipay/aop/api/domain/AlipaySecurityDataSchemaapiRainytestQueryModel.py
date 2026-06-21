#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UserInfoDemo import UserInfoDemo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataSchemaapiRainytestQueryModel(AlipayModel):
    demo_body: Optional[str] = None
    demo_path: Optional[str] = None
    demo_query: Optional[str] = None
    test: Optional[UserInfoDemo] = None
