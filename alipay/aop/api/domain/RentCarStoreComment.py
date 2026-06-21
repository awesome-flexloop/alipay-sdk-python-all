#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentCarStoreComment(AlipayModel):
    comment_content: Optional[str] = None
    comment_time: Optional[str] = None
    comment_type: Optional[str] = None
