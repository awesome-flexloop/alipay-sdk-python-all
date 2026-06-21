#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MultiChannelJoinGiftRecordVO(AlipayModel):
    channel_list: Optional[str] = None
    channel_name_list: Optional[str] = None
    expire_cnt: Optional[str] = None
    gift_cnt: Optional[str] = None
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    init_cnt: Optional[str] = None
    invalid_cnt: Optional[str] = None
    suspend_cnt: Optional[str] = None
    valid_cnt: Optional[str] = None
