#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserFeedbackResult(AlipayModel):
    app_name: Optional[str] = None
    biz_id: Optional[str] = None
    biz_level_update: Optional[str] = None
    channel_id: Optional[str] = None
    city: Optional[str] = None
    clientproduct_version: Optional[str] = None
    cls_intention: Optional[str] = None
    content: Optional[str] = None
    date: Optional[str] = None
    device_model: Optional[str] = None
    dm_subject: Optional[str] = None
    emotion: Optional[str] = None
    handle_status: Optional[str] = None
    handle_time: Optional[str] = None
    id: Optional[str] = None
    last_deal_emp_id: Optional[str] = None
    new_category: Optional[str] = None
    new_category_name: Optional[str] = None
    open_id: Optional[str] = None
    os_type: Optional[str] = None
    os_version: Optional[str] = None
    picture: Optional[str] = None
    platform_id: Optional[str] = None
    replays_id: Optional[str] = None
    url: Optional[str] = None
    userid: Optional[str] = None
