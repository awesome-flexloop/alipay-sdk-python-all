#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MlmParamTest(AlipayModel):
    param_mlm_a: Optional[str] = None
    param_mlm_b: Optional[str] = None
    param_mlm_c: Optional[str] = None
    param_mlm_d: Optional[str] = None
    param_mlm_e: Optional[str] = None
