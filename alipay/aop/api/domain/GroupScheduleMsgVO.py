#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GroupMsgScheduleConfigVO import GroupMsgScheduleConfigVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupScheduleMsgVO(AlipayModel):
    biz_id: Optional[str] = None
    error_msg: Optional[str] = None
    group_ids: Optional[str] = None
    group_msg_schedule_config: Optional[GroupMsgScheduleConfigVO] = None
    msg_id: Optional[str] = None
    msg_type: Optional[str] = None
    send_batch: Optional[str] = None
    send_status: Optional[str] = None
    send_strategy: Optional[str] = None
    send_time: Optional[str] = None
    title: Optional[str] = None
