#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LogicalRuleItemDTO(AlipayModel):
    crowd_name: Optional[str] = None
    ext_crowd_key: Optional[str] = None
    gmt_expired_time: Optional[str] = None
    schedule_type: Optional[str] = None
    type: Optional[str] = None
