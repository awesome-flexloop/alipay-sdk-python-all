#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalopUcdpApebehaviorSyncModel(AlipayModel):
    action_type: Optional[str] = None
    channel: Optional[str] = None
    custom_id: Optional[str] = None
    goods_id: Optional[str] = None
    item_id_list: Optional[str] = None
    item_num: Optional[str] = None
    log_time: Optional[str] = None
    material_id: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    page_stay: Optional[str] = None
    pay_amount: Optional[str] = None
    pos: Optional[str] = None
    project_id: Optional[str] = None
    scene: Optional[str] = None
    spm: Optional[str] = None
    trace_id: Optional[str] = None
    user_id: Optional[str] = None
    user_id_type: Optional[str] = None
    video_duration: Optional[str] = None
    video_play: Optional[str] = None
