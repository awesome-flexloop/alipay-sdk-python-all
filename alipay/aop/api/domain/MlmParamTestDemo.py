#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MlmParamTest import MlmParamTest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MlmParamTestDemo(AlipayModel):
    param_a: Optional[str] = None
    param_a_openid: Optional[str] = None
    param_complex: Optional[MlmParamTest] = None
