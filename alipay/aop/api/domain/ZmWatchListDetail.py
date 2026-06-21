#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ZmWatchListExtendInfo import ZmWatchListExtendInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmWatchListDetail(AlipayModel):
    biz_code: Optional[str] = None
    code: Optional[str] = None
    extend_info: Optional[List[ZmWatchListExtendInfo]] = None
    level: Optional[str] = None
    refresh_time: Optional[str] = None
    settlement: Optional[str] = None
    statement: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
