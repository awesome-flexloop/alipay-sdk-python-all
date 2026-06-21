#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAuthRecordByinviterQueryModel(AlipayModel):
    check_expire: Optional[str] = None
    invited_id: Optional[str] = None
    invited_openid: Optional[str] = None
    invited_status: Optional[str] = None
    inviter_id: Optional[str] = None
    inviter_openid: Optional[str] = None
    inviter_status: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    scene_id: Optional[str] = None
