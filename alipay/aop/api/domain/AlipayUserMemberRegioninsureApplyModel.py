#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserMemberRegioninsureApplyModel(AlipayModel):
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    user_id: Optional[str] = None
    xlight_biz_id: Optional[str] = None
