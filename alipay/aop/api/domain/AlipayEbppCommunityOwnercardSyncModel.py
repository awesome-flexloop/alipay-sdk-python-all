#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityOwnercardSyncModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    biz_type: Optional[str] = None
    card_expired_time: Optional[str] = None
    card_id: Optional[str] = None
    community_id: Optional[str] = None
    is_room_info_desensitization: Optional[str] = None
    parent_card_id: Optional[str] = None
    room_id: Optional[str] = None
    room_info: Optional[str] = None
    status: Optional[str] = None
    sub_biz_type: Optional[str] = None
    user_type: Optional[str] = None
