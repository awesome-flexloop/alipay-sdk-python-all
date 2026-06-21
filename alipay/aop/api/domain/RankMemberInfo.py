#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RankMemberInfo(AlipayModel):
    group_name: Optional[str] = None
    member_name: Optional[str] = None
    out_member_id: Optional[str] = None
    rank: Optional[str] = None
    rank_detail: Optional[str] = None
