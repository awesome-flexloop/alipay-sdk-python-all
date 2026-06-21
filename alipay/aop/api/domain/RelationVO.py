#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RelationVO(AlipayModel):
    oppo_account_name: Optional[str] = None
    oppo_child_id: Optional[str] = None
    oppo_head_url: Optional[str] = None
    oppo_nick_name: Optional[str] = None
    oppo_real_name: Optional[str] = None
