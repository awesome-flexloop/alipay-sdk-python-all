#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupPromoteChannelVO(AlipayModel):
    delete_tag: Optional[str] = None
    desc: Optional[str] = None
    id: Optional[str] = None
    key: Optional[str] = None
    name: Optional[str] = None
    promote_link: Optional[str] = None
