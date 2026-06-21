#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpiDetectionDetail(AlipayModel):
    code: Optional[str] = None
    content: Optional[str] = None
    data_id: Optional[str] = None
    details: Optional[str] = None
    label: Optional[str] = None
    msg: Optional[str] = None
    rate: Optional[str] = None
    scene: Optional[str] = None
    suggestion: Optional[str] = None
    task_id: Optional[str] = None
