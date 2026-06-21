#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GroupMsgVO import GroupMsgVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupWelcomeMsgVO(AlipayModel):
    welcome_group_msg: Optional[GroupMsgVO] = None
    welcome_text: Optional[str] = None
