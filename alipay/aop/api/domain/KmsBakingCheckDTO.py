#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KmsBakingCheckDTO(AlipayModel):
    end_time: Optional[str] = None
    start_time: Optional[str] = None
    sync_count: Optional[str] = None
    sync_time: Optional[str] = None
