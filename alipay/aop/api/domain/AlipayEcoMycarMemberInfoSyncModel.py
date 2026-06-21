#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarMemberInfoSyncModel(AlipayModel):
    card_id: Optional[str] = None
    closed: Optional[str] = None
    issuance_date: Optional[str] = None
    occur_time: Optional[str] = None
    open_date: Optional[str] = None
    open_id: Optional[str] = None
    operator_uid: Optional[str] = None
    purchase_time: Optional[str] = None
    scene_id: Optional[str] = None
    user_id: Optional[str] = None
    valid_date: Optional[str] = None
