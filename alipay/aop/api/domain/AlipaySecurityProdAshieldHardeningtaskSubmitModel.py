#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ClassMethodConfig import ClassMethodConfig
from alipay.aop.api.domain.RuntimeProtectConfig import RuntimeProtectConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdAshieldHardeningtaskSubmitModel(AlipayModel):
    assets_protect: Optional[str] = None
    assets_protect_config: Optional[str] = None
    enable_life_func: Optional[str] = None
    file_url: Optional[str] = None
    javatoc_jni_config: Optional[List[ClassMethodConfig]] = None
    runtime_protect_config: Optional[RuntimeProtectConfig] = None
    so_protect: Optional[str] = None
    so_protect_config: Optional[str] = None
