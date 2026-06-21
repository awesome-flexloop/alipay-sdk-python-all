#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCplifeNoticeDeleteModel(AlipayModel):
    community_id_set: Optional[str] = None
    notice_id: Optional[str] = None
