#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FunctionInfo(AlipayModel):
    function_description: Optional[str] = None
    function_name: Optional[str] = None
    version_description: Optional[str] = None
    version_name: Optional[str] = None
