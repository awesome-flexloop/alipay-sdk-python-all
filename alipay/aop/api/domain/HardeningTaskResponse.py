#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HardeningTaskResponse(AlipayModel):
    after_md_five: Optional[str] = None
    after_size: Optional[str] = None
    status: Optional[str] = None
    task_id: Optional[str] = None
