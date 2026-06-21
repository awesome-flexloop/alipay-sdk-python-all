#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneContentCommunityContentEventSaveModel(AlipayModel):
    content: Optional[str] = None
    source: Optional[str] = None
    time: Optional[str] = None
    title: Optional[str] = None
