#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentLiveCommentDeleteModel(AlipayModel):
    alipay_comment_id: Optional[str] = None
    out_live_id: Optional[str] = None
    scene: Optional[str] = None
