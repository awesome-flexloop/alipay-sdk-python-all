#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskMarkerInfo(AlipayModel):
    logo: Optional[str] = None
    marker_desc: Optional[str] = None
    marker_name: Optional[str] = None
    marker_type: Optional[str] = None
    personal_count: Optional[str] = None
    total_count: Optional[str] = None
