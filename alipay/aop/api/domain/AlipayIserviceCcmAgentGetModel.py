#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmAgentGetModel(AlipayModel):
    external_user_id: Optional[str] = None
    id: Optional[str] = None
    job_number: Optional[str] = None
    user_channel: Optional[str] = None
