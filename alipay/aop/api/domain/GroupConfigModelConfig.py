#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupConfigModelConfig(AlipayModel):
    check_condition: Optional[str] = None
    need_block_check: Optional[str] = None
    user_relate_type: Optional[str] = None
