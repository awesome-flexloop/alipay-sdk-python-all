#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TagSnInfoListRequest(AlipayModel):
    tag_id: Optional[str] = None
    tag_sn: Optional[str] = None
