#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpEntityMonitorUploadModel(AlipayModel):
    entity_list: Optional[str] = None
    entity_type: Optional[str] = None
    solution_id: Optional[str] = None
    zhima_pid: Optional[str] = None
