#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishGroupDetailInfo import KbdishGroupDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishGroupInfo(AlipayModel):
    create_user: Optional[str] = None
    detail_list: Optional[List[KbdishGroupDetailInfo]] = None
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    group_rule: Optional[str] = None
    group_version: Optional[str] = None
    merchant_id: Optional[str] = None
    min_count_limit: Optional[str] = None
    status: Optional[str] = None
    unit_count_limit: Optional[str] = None
    update_user: Optional[str] = None
