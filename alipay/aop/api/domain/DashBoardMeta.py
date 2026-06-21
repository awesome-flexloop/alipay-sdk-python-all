#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DashBoardMeta(AlipayModel):
    auth_status: Optional[str] = None
    create_time: Optional[str] = None
    dashboard_id: Optional[str] = None
    dashboard_name: Optional[str] = None
