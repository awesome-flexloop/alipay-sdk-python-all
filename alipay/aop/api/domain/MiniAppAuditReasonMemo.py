#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppAuditReasonMemo(AlipayModel):
    memo: Optional[str] = None
    memo_image_list: Optional[str] = None
