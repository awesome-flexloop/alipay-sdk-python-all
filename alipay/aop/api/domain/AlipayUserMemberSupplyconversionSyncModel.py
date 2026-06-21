#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserMemberSupplyconversionSyncModel(AlipayModel):
    biz_date: Optional[str] = None
    biz_id: Optional[str] = None
    ch_info: Optional[str] = None
    conversion_id: Optional[str] = None
    open_id: Optional[str] = None
    scm: Optional[str] = None
    user_id: Optional[str] = None
