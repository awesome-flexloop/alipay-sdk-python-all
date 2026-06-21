#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHotelLockerUserinfoSyncModel(AlipayModel):
    open_id: Optional[str] = None
    org_group_code: Optional[str] = None
    user_id: Optional[str] = None
    user_relate_id: Optional[str] = None
    user_relate_type: Optional[str] = None
