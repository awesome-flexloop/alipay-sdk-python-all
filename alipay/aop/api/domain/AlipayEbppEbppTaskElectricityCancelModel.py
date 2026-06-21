#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppEbppTaskElectricityCancelModel(AlipayModel):
    cancel_reason: Optional[str] = None
    out_task_id: Optional[str] = None
