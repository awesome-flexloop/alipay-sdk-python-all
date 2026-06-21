#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseMegagameTaskSyncModel(AlipayModel):
    fail_msg: Optional[str] = None
    id: Optional[str] = None
    machine_score: Optional[str] = None
    task_status: Optional[str] = None
