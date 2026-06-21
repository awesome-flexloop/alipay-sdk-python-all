#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CloudbusUserInfo import CloudbusUserInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MetroOdItem(AlipayModel):
    dest_geo: Optional[str] = None
    od: Optional[str] = None
    time: Optional[str] = None
    user_info: Optional[CloudbusUserInfo] = None
    week_od: Optional[str] = None
    work_od: Optional[str] = None
