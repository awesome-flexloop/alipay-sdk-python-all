#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotContentSyncModel(AlipayModel):
    content_list: Optional[str] = None
    request_id: Optional[str] = None
    scene_code: Optional[str] = None
