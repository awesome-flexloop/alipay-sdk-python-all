#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserJobcardApplySyncModel(AlipayModel):
    apply_status: Optional[str] = None
    biz_time: Optional[str] = None
    channel: Optional[str] = None
    job_id: Optional[str] = None
    out_apply_id: Optional[str] = None
    user_id: Optional[str] = None
