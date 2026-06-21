#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenModuleData import OpenModuleData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenPayResultModule(AlipayModel):
    open_module_data: Optional[OpenModuleData] = None
    type: Optional[str] = None
