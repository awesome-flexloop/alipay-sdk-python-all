#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseChatGnameModifyModel(AlipayModel):
    group_id: Optional[str] = None
    group_name: Optional[str] = None
