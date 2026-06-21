#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RuntimeProtectConfig(AlipayModel):
    anti_debug: Optional[str] = None
    anti_emulator: Optional[str] = None
    anti_hook: Optional[str] = None
    anti_inject: Optional[str] = None
    anti_multi_app: Optional[str] = None
    anti_root: Optional[str] = None
    anti_signature: Optional[str] = None
