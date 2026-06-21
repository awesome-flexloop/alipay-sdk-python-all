#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseMegagameTaskQueryModel(AlipayModel):
    run_task_time_out_minutes: Optional[str] = None
    team_id: Optional[str] = None
