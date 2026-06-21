#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NotifyParam import NotifyParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseBcMsgSendModel(AlipayModel):
    app_min_version: Optional[str] = None
    biz_app_id: Optional[str] = None
    biz_context: Optional[str] = None
    biz_memo: Optional[str] = None
    biz_type: Optional[str] = None
    channel: Optional[str] = None
    client_msg_id: Optional[str] = None
    consumer_open_id: Optional[str] = None
    consumer_user_id: Optional[str] = None
    hidden_side: Optional[str] = None
    link: Optional[str] = None
    mark_read: Optional[str] = None
    merchant_entity_id: Optional[str] = None
    message_time: Optional[str] = None
    monitor_param_map: Optional[str] = None
    msg_op_type: Optional[str] = None
    next_msg_content: Optional[str] = None
    notify_param: Optional[NotifyParam] = None
    receiver_id: Optional[str] = None
    receiver_open_id: Optional[str] = None
    receiver_user_type: Optional[str] = None
    relation_type: Optional[str] = None
    sender_id: Optional[str] = None
    sender_open_id: Optional[str] = None
    session_id: Optional[str] = None
    template_code: Optional[str] = None
    template_data: Optional[str] = None
