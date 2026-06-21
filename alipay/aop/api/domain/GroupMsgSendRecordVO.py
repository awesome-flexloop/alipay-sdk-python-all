#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupInstanceMsgSendDetailVO import GroupInstanceMsgSendDetailVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupMsgSendRecordVO(AlipayModel):
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    send_detail_list: Optional[List[GroupInstanceMsgSendDetailVO]] = None
