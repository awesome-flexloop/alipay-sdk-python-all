#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupMsgAutoreplyActionConfigVO(AlipayModel):
    image_id: Optional[str] = None
    link: Optional[str] = None
    link_desc: Optional[str] = None
    link_image_id: Optional[str] = None
    link_title: Optional[str] = None
    msg_type: Optional[str] = None
    text: Optional[str] = None
