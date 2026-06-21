#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AliveSubtitleExt import AliveSubtitleExt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneContentCommunitySubtitleQueryModel(AlipayModel):
    content: Optional[str] = None
    ext: Optional[AliveSubtitleExt] = None
    live_id: Optional[str] = None
