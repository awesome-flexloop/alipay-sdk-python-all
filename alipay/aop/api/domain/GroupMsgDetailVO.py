#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupMessageVO import GroupMessageVO
from alipay.aop.api.domain.GroupMsgScheduleConfigVO import GroupMsgScheduleConfigVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupMsgDetailVO(AlipayModel):
    at_all: Optional[str] = None
    biz_id: Optional[str] = None
    error_msg: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    group_ids: Optional[str] = None
    group_msg_schedule_config: Optional[GroupMsgScheduleConfigVO] = None
    merchant_name: Optional[str] = None
    msg_data: Optional[GroupMessageVO] = None
    msg_data_list: Optional[List[GroupMessageVO]] = None
    msg_id: Optional[str] = None
    send_batch: Optional[str] = None
    send_status: Optional[str] = None
    send_strategy: Optional[str] = None
    send_time: Optional[str] = None
    title: Optional[str] = None
