#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LearnCenterContentInfo(AlipayModel):
    code: Optional[str] = None
    description: Optional[str] = None
    mobile_url: Optional[str] = None
    pc_url: Optional[str] = None
    publish_time: Optional[str] = None
    title: Optional[str] = None
