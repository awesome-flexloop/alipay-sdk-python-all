#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupInstanceMsgSendDetailVO(AlipayModel):
    group_instance_id: Optional[str] = None
    group_instance_name: Optional[str] = None
    group_instance_record_id: Optional[str] = None
    send_time: Optional[str] = None
    status: Optional[str] = None
    tips: Optional[str] = None
