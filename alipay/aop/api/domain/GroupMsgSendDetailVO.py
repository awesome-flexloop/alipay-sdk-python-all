#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupMsgDetailVO import GroupMsgDetailVO
from alipay.aop.api.domain.GroupMsgSendRecordVO import GroupMsgSendRecordVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupMsgSendDetailVO(AlipayModel):
    msg_detail: Optional[GroupMsgDetailVO] = None
    send_record_list: Optional[List[GroupMsgSendRecordVO]] = None
