#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FeedbackSubItem(AlipayModel):
    score: Optional[str] = None
    sub_item_desc: Optional[str] = None
    sub_item_key: Optional[str] = None
