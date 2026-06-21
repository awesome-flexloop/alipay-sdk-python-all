#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoyagerUserInfo(AlipayModel):
    traffic_side_id: Optional[str] = None
    traffic_side_open_id: Optional[str] = None
    voyager_user_id: Optional[str] = None
