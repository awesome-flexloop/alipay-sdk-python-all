#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishGroupDetailSimplifyInfo import KbdishGroupDetailSimplifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishGroupSimplifyInfo(AlipayModel):
    activity_info: Optional[str] = None
    group_detail_list: Optional[List[KbdishGroupDetailSimplifyInfo]] = None
    group_rule: Optional[str] = None
    name: Optional[str] = None
