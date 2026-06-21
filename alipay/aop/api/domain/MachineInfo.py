#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MachineInfo(AlipayModel):
    machine_count: Optional[str] = None
    machine_model: Optional[str] = None
    machine_type: Optional[str] = None
