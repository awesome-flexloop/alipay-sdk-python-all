#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MachineType(AlipayModel):
    attribute: Optional[str] = None
    floor_num: Optional[str] = None
    machine_type_id: Optional[str] = None
    remark: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
