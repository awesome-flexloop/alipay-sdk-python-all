#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsVirtualprizeTemplateSyncModel(AlipayModel):
    action_open: Optional[str] = None
    action_url: Optional[str] = None
    biz_type: Optional[str] = None
    detail_picture: Optional[str] = None
    detail_unreceived_picture: Optional[str] = None
    detail_url: Optional[str] = None
    out_prize_id: Optional[str] = None
    picture: Optional[str] = None
    prize_name: Optional[str] = None
    prize_type: Optional[str] = None
    receive_type: Optional[str] = None
    rule_desc: Optional[str] = None
    share_memo: Optional[str] = None
    share_title: Optional[str] = None
    status: Optional[str] = None
    unreceived_picture: Optional[str] = None
    visible_type: Optional[str] = None
