#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmAgentSchedulelogQueryModel(AlipayModel):
    agent_ids: Optional[str] = None
    ccs_instance_id: Optional[str] = None
    end_time: Optional[str] = None
    limit: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    start_id: Optional[str] = None
    start_time: Optional[str] = None
