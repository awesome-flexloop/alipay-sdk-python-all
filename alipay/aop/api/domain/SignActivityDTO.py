#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignActivityDTO(AlipayModel):
    activity_end_time: Optional[str] = None
    activity_entry_time: Optional[str] = None
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    activity_start_time: Optional[str] = None
    activity_tag_name: Optional[str] = None
    activity_type: Optional[str] = None
