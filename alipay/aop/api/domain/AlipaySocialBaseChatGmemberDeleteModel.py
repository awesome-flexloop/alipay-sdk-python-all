#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseChatGmemberDeleteModel(AlipayModel):
    group_id: Optional[str] = None
    uids: Optional[str] = None
